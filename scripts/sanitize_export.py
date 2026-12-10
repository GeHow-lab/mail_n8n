#!/usr/bin/env python3
"""把 n8n 连接器取回的工作流内容脱敏，写成可提交的 JSON 文件。

用法：
    python3 scripts/sanitize_export.py <原始文件> <输出文件> [--ids .local/n8n_ids.json]

原始文件可以是连接器 get_workflow_details 的整段返回（外面包一层 {"workflow": ...}），
也可以是一个裸的工作流对象。只用 Python 标准库，兼容 Python 3.9。

做了什么：
- 顶层只留导入需要的字段：name、description、nodes、connections、settings（以及非空的 nodeGroups）。
  去掉 id、versionId、activeVersionId、parentFolderId、publicationStatus、scopes、
  createdAt、updatedAt、triggerInfo、meta、pinData、tags、shared、activeVersion 等实例相关字段。
  active 一律写成 false（未发布）。
- 节点：
  - 节点 id（画布上的节点标识）不删，改成由节点名算出的固定 UUID（uuid5）。原因见 evidence/S0/export.md。
  - 去掉 webhookId；凭证只留 name，去掉 id。
  - 资源定位器（__rl）：去掉 cachedResultUrl；如果值是白名单里的数据表 ID，改成按表名引用。
- 全文：实例主机名替换成 <instance-host>；settings 里的 errorWorkflow、callerIds 去掉。
- 最后自检：输出里如果还出现白名单里的任何 ID 或主机名，退出码 2，不写文件。

退出码：0 成功；1 参数或文件错误；2 脱敏后仍有残留。
"""
import argparse
import json
import os
import re
import sys
import uuid

# 固定的命名空间，只用来从节点名算出稳定的节点 UUID；不是任何 n8n 实例里的 ID。
NODE_ID_NAMESPACE = uuid.UUID("6f1f2b9e-1c1d-4c55-9d7a-000000000000")

KEEP_TOP = ["name", "description", "nodes", "connections", "settings"]
DROP_SETTINGS = {"errorWorkflow", "callerIds"}
DROP_NODE_KEYS = {"webhookId"}


def load_ids(path):
    """读白名单，返回 (所有 ID 字符串的集合, 数据表 ID->表名, 主机名或 None)。"""
    if not path or not os.path.exists(path):
        return set(), {}, None
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    ids = set()

    def walk(v, key=None):
        if isinstance(v, dict):
            for k, x in v.items():
                walk(x, k)
        elif isinstance(v, list):
            for x in v:
                walk(x, key)
        elif isinstance(v, str) and key != "instance_host" and v:
            ids.add(v)

    walk(data)
    tables = {v: k for k, v in (data.get("data_tables") or {}).items()}
    host = data.get("instance_host")
    return ids, tables, host


def scrub_value(v, tables, host):
    if isinstance(v, dict):
        if v.get("__rl") is True:
            v = dict(v)
            v.pop("cachedResultUrl", None)
            val = v.get("value")
            if v.get("mode") in ("list", "id") and isinstance(val, str) and val in tables:
                return {"__rl": True, "mode": "name", "value": tables[val]}
        out = {}
        for k, x in v.items():
            if k == "cachedResultUrl":
                continue
            out[k] = scrub_value(x, tables, host)
        return out
    if isinstance(v, list):
        return [scrub_value(x, tables, host) for x in v]
    if isinstance(v, str) and host and host in v:
        return v.replace(host, "<instance-host>")
    return v


def sanitize(raw, tables, host):
    wf = raw.get("workflow", raw) if isinstance(raw, dict) else None
    if not isinstance(wf, dict) or "nodes" not in wf or "connections" not in wf:
        raise ValueError("输入里没有 nodes / connections，不像工作流")

    out = {}
    for k in KEEP_TOP:
        if k in wf and wf[k] is not None:
            out[k] = wf[k]

    nodes = []
    for n in wf["nodes"]:
        n2 = {k: v for k, v in n.items() if k not in DROP_NODE_KEYS}
        n2["id"] = str(uuid.uuid5(NODE_ID_NAMESPACE, n["name"]))
        if "credentials" in n2 and isinstance(n2["credentials"], dict):
            n2["credentials"] = {
                ctype: {"name": c.get("name")} if isinstance(c, dict) else c
                for ctype, c in n2["credentials"].items()
            }
        n2["parameters"] = scrub_value(n2.get("parameters", {}), tables, host)
        nodes.append(n2)
    out["nodes"] = nodes

    out["connections"] = scrub_value(wf["connections"], tables, host)
    settings = {k: v for k, v in (wf.get("settings") or {}).items() if k not in DROP_SETTINGS}
    out["settings"] = settings

    groups = wf.get("nodeGroups") or []
    if groups:
        out["nodeGroups"] = [{k: v for k, v in g.items() if k != "id"} for g in groups]

    out["active"] = False
    out["pinData"] = {}
    return scrub_value(out, tables, host)


def residue(text, ids, host):
    found = []
    if host and host in text:
        found.append(host)
    for i in sorted(ids):
        if i in text:
            found.append(i)
    if re.search(r"[a-z0-9-]+\.app\.n8n\.cloud", text):
        found.append("*.app.n8n.cloud")
    return found


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--ids", default=".local/n8n_ids.json")
    a = ap.parse_args(argv)

    try:
        with open(a.src, encoding="utf-8") as f:
            raw = json.load(f)
    except (OSError, ValueError) as e:
        print("读不了原始文件：%s" % e, file=sys.stderr)
        return 1
    ids, tables, host = load_ids(a.ids)
    if not ids:
        print("警告：没读到白名单 %s，只做通用脱敏" % a.ids, file=sys.stderr)

    try:
        out = sanitize(raw, tables, host)
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1

    text = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
    left = residue(text, ids, host)
    if left:
        print("脱敏后仍有残留，未写文件：%d 处（内容不打印）" % len(left), file=sys.stderr)
        return 2

    d = os.path.dirname(a.dst)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(a.dst, "w", encoding="utf-8") as f:
        f.write(text)

    src_wf = raw.get("workflow", raw)
    src_names = [n["name"] for n in src_wf["nodes"]]
    dst_names = [n["name"] for n in out["nodes"]]
    print("节点数：原始 %d，脱敏后 %d" % (len(src_names), len(dst_names)))
    print("节点名一致：%s" % ("是" if src_names == dst_names else "否"))
    for s in src_names:
        print("  - %s" % s)
    print("已写入 %s" % a.dst)
    return 0 if src_names == dst_names else 2


if __name__ == "__main__":
    sys.exit(main())
