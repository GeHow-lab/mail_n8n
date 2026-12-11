#!/usr/bin/env python3
"""把 n8n 连接器取回的工作流内容脱敏，写成可提交的 JSON 文件。

用法：
    python3 scripts/sanitize_export.py <原始文件> <输出文件> [--ids .local/n8n_ids.json]

原始文件可以是连接器 get_workflow_details 的整段返回（外面包一层 {"workflow": ...}），
也可以是一个裸的工作流对象。只用 Python 标准库，兼容 Python 3.9。

做了什么：
- 顶层只留导入需要的字段：name、description、nodes、connections、settings。
  其余（id、versionId、activeVersionId、parentFolderId、publicationStatus、scopes、
  createdAt、updatedAt、triggerInfo、meta、pinData、tags、shared、activeVersion 等）都去掉。
  active 一律写成 false（未发布），pinData 写成 {}。nodeGroups 非空时报错（形状没核实过）。
- 节点：
  - 节点 id（画布上的节点标识）不删，改成由节点名算出的固定 UUID（uuid5）。原因见 evidence/S0/export.md。
  - 任何位置的 webhookId、cachedResultUrl 去掉。
  - 凭证只认 {"凭证类型": {"name": 凭证名, ...}}，输出只留 name；别的形状（裸字符串、数字、列表、
    没有凭证名的对象）报错退出。
  - 数据表引用（dataTableId）输出只有一种形状：{"__rl": true, "mode": "name", "value": 表名}，
    表名是非空的字面字符串（不以 = 开头，不像 n8n 的 ID）。别的形状（表达式、数字、裸字符串、
    按下拉值或按 ID 引用、mode 是 name 但值不对）：值正好是白名单里登记的表 ID（数字也算；
    "=ID" 这种不带 {{ }} 的表达式按字面值算）就改写成按表名引用，否则报错退出。
  - workflowId（子工作流引用，plan.md 1.3 不用子工作流）、executionId、credentialId、projectId、
    folderId、versionId、errorWorkflow、callerIds 出现在节点参数的任何位置都报错退出。
  - 资源定位器（带 __rl 的对象）只认 dataTableId 和 model（模型名）两个参数，别的参数名报错退出。
- 全文：实例主机名（不分大小写）替换成 <instance-host>；settings 里的 errorWorkflow、callerIds、
  availableInMCP 去掉（availableInMCP 见 DECISIONS D-008）。
- 最后两道关：
  1) 形状检查 validate_export()：输出必须完全符合上面的形状（顶层、节点、凭证、表引用、连线、
     settings 都按允许名单查，不认识的字段一律报错）。红线自检对 workflows/*.json 用的是同一个函数。
  2) 残留检查：输出里如果还出现白名单里的任何 ID、主机名或 *.app.n8n.cloud（不分大小写，
     也查 Unicode 规范化之后的文本），或者键名是 id 或以 Id 结尾的字段的值里出现像 n8n ID 的
     16 位字母数字（同时含数字、大写、小写，不在白名单里也算），不写文件。提示词、Code、数据等
     别的地方的 16 位字母数字（比如假订单号）不算残留。

退出码：0 成功；1 参数或文件错误；2 有无法脱敏的引用、形状不对，或脱敏后仍有残留（都不写文件）。
输出里不打印命中的 ID 本身。
"""
import argparse
import json
import os
import re
import sys
import unicodedata
import uuid

# 固定的命名空间，只用来从节点名算出稳定的节点 UUID；不是任何 n8n 实例里的 ID。
NODE_ID_NAMESPACE = uuid.UUID("6f1f2b9e-1c1d-4c55-9d7a-000000000000")

KEEP_TOP = ["name", "description", "nodes", "connections", "settings"]
DROP_SETTINGS = {"errorWorkflow", "callerIds", "availableInMCP"}
# 任何位置都直接去掉的键（值是实例生成的标识或带实例地址的链接）
DROP_ANYWHERE = {"webhookId", "cachedResultUrl"}

# ---------- 形状规则（红线自检 check_redlines.py 也用这一套）----------

EXPORT_TOP_KEYS = {"name", "description", "nodes", "connections", "settings", "active", "pinData"}
NODE_KEYS = {
    "id", "name", "type", "typeVersion", "position", "parameters", "credentials",
    "disabled", "notes", "notesInFlow", "retryOnFail", "maxTries", "waitBetweenTries",
    "alwaysOutputData", "executeOnce", "onError", "continueOnFail",
}
# settings 只认这些键，值只能是字符串、数字或布尔。availableInMCP 不是 ID，自检不拦；脱敏照 D-008 去掉。
SETTINGS_KEYS = {
    "executionOrder", "saveManualExecutions", "saveDataErrorExecution", "saveDataSuccessExecution",
    "saveExecutionProgress", "executionTimeout", "timezone", "callerPolicy", "availableInMCP",
    "binaryMode",  # 2026-12-11 S1 加：界面保存时写入的二进制数据存放方式，是工作流自己的设置，原样保留
}
SETTINGS_ID_KEYS = {"errorWorkflow", "callerIds"}  # 指向别的工作流的 ID
TABLE_REF_KEYS = {"dataTableId"}
DATA_TABLE_NODE_TYPES = {"n8n-nodes-base.dataTable", "n8n-nodes-base.dataTableTool"}
# 节点参数里任何位置都不许出现的键（不管值是什么形状）：它们的值是实例里对象的 ID
FORBIDDEN_PARAM_KEYS = {
    "workflowId": "子工作流引用（plan.md 1.3：本作品不用子工作流）",
    "executionId": "执行记录 ID",
    "credentialId": "凭证 ID",
    "projectId": "项目 ID",
    "folderId": "文件夹 ID",
    "versionId": "工作流版本 ID",
    "errorWorkflow": "错误工作流 ID",
    "callerIds": "调用方工作流 ID",
    "webhookId": "webhook ID",
    "cachedResultUrl": "带实例地址的链接",
}
WEBHOOK_PATH_KEYS = {"path", "webhookSuffix"}

# 资源定位器（带 __rl 的对象）只认这两个参数：dataTableId 按上面的唯一形状；model 是模型名，不是实例对象。
# 别的参数名出现资源定位器一律报错：先确认它不指向实例里的对象，再加进来。
RL_KEYS = {"dataTableId", "model"}
MODEL_RL_MODES = {"list", "id"}

_ID_LIKE = re.compile(r"[A-Za-z0-9]{16}")
_ID_RUN = re.compile(r"[A-Za-z0-9]{16,}")
ID_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9])[A-Za-z0-9]{16}(?![A-Za-z0-9])")
# 打印时不遮挡的字段名（它们是 n8n 的字段名，不是 ID）
KNOWN_WORDS = {"cachedResultName", "cachedResultUrl", "__rl", "mode", "value"}
UUID_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")
_HOSTISH = re.compile(r"[A-Za-z0-9-]+\.[A-Za-z0-9-]+\.[A-Za-z]{2,}")
_EMAILISH = re.compile(r"[^\s@]+@[^\s@]+")
CONN_TYPE_RE = re.compile(r"main|ai_[A-Za-z]+")
KNOWN_RL_MODES = {"list", "id", "url", "name"}


def node_uuid(name):
    return str(uuid.uuid5(NODE_ID_NAMESPACE, name))


def normalize(text):
    """Unicode NFKC 规范化，并去掉不可见的格式字符（零宽空格之类）。"""
    t = unicodedata.normalize("NFKC", text)
    return "".join(ch for ch in t if unicodedata.category(ch) != "Cf")


def looks_like_n8n_id(s):
    """n8n 的工作流、项目、文件夹、数据表、凭证 ID 都是 16 位字母数字。
    16 位字母数字、并且含数字或大写字母，就当成 ID（随机 ID 不满足这条的概率约百万分之一）。"""
    s = normalize(s).strip()
    return bool(_ID_LIKE.fullmatch(s)) and any(c.isdigit() or c.isupper() for c in s)


def id_like_tokens(text):
    """文本里"单独成词的 16 位字母数字、同时含数字、大写、小写"的片段。
    n8n 的随机 ID 约 94% 满足这条；驼峰写法的英文标识符一般不含数字，不会命中。"""
    return [t for t in ID_TOKEN_RE.findall(text)
            if any(c.isdigit() for c in t) and any(c.isupper() for c in t) and any(c.islower() for c in t)]


def id_field_tokens(v, in_id=False):
    """工作流 JSON 里键名是 id 或以 Id 结尾的字段，它的值（含里面嵌的字符串）中像 n8n ID 的片段。
    "像 ID"的启发式只用在这里：提示词、Code、数据和别的字段里的 16 位假订单号不算（第 3 轮审查第 3 条）。"""
    if isinstance(v, dict):
        return [t for k, x in v.items()
                for t in id_field_tokens(x, in_id or k == "id" or (isinstance(k, str) and k.endswith("Id")))]
    if isinstance(v, list):
        return [t for x in v for t in id_field_tokens(x, in_id)]
    return id_like_tokens(v) + id_like_tokens(normalize(v)) if in_id and isinstance(v, str) else []


def show(s):
    """打印用：像 ID、UUID、邮箱、主机名的内容不打印。"""
    if not isinstance(s, str):
        return "<%s>" % type(s).__name__
    if (s in KNOWN_WORDS or s in EXPORT_TOP_KEYS or s in NODE_KEYS or s in SETTINGS_KEYS
            or s in FORBIDDEN_PARAM_KEYS or s in RL_KEYS):
        return s
    if (_EMAILISH.search(s) or UUID_RE.search(s) or _HOSTISH.search(s) or len(s) > 60
            or any(looks_like_n8n_id(m) or len(m) > 16 for m in _ID_RUN.findall(s))):
        return "<不打印>"
    return s


def kind(v):
    if v is None:
        return "空值（null）"
    if isinstance(v, bool):
        return "布尔"
    if isinstance(v, (int, float)):
        return "数字"
    if isinstance(v, str):
        return "表达式" if v.startswith("=") else "裸字符串"
    if isinstance(v, list):
        return "列表"
    return "对象"


def table_ref_problem(v):
    """None = 是唯一认可的形状 {"__rl": true, "mode": "name", "value": 表名}；否则返回原因（不含值本身）。"""
    if not isinstance(v, dict):
        return "不是对象，是%s" % kind(v)
    extra = set(v) - {"__rl", "mode", "value"}
    if extra:
        return "多了字段 %s" % "、".join(sorted(show(k) for k in extra))
    if v.get("__rl") is not True:
        return "__rl 不是 true"
    mode = v.get("mode")
    if mode != "name":
        return "mode 不是 name（是 %s）" % (mode if isinstance(mode, str) and mode in KNOWN_RL_MODES else kind(mode))
    val = v.get("value")
    if not isinstance(val, str):
        return "value 不是字符串，是%s" % kind(val)
    if not val.strip():
        return "value 是空的"
    if val.startswith("="):
        return "value 是表达式"
    if val != val.strip():
        return "value 前后有空白"
    if normalize(val) != val:
        return "value 里有不可见字符或全角字符"
    if looks_like_n8n_id(val):
        return "value 看起来是 n8n 的 ID，不是表名"
    return None


def model_ref_problem(v):
    """模型选择器 model：{"__rl": true, "mode": "list"|"id", "value": 模型名, 可选 cachedResultName}。"""
    extra = set(v) - {"__rl", "mode", "value", "cachedResultName"}
    if extra:
        return "多了字段 %s" % "、".join(sorted(show(k) for k in extra))
    if v.get("__rl") is not True:
        return "__rl 不是 true"
    mode = v.get("mode")
    if not (isinstance(mode, str) and mode in MODEL_RL_MODES):
        return "mode 不是 list 或 id（是 %s）" % (mode if isinstance(mode, str) and mode in KNOWN_RL_MODES else kind(mode))
    val = v.get("value")
    if not isinstance(val, str) or not val.strip() or val.startswith("="):
        return "value 不是非空的字面模型名（是%s）" % kind(val)
    if looks_like_n8n_id(val):
        return "value 看起来是 n8n 的 ID，不是模型名"
    if "cachedResultName" in v and not isinstance(v["cachedResultName"], str):
        return "cachedResultName 不是字符串"
    return None


def _walk_params(v, path, where, add):
    if isinstance(v, dict):
        for k, x in v.items():
            p = path + [show(k)]
            ps = "/".join(map(str, p))
            if k in FORBIDDEN_PARAM_KEYS:
                add("R2", where, "不允许的字段 %s：%s（%s）" % (k, FORBIDDEN_PARAM_KEYS[k], ps))
            if k in TABLE_REF_KEYS:
                why = table_ref_problem(x)
                if why:
                    add("R2", where, "表引用只认 {__rl: true, mode: name, value: 表名}：%s（%s）" % (why, ps))
            elif isinstance(x, dict) and "__rl" in x:
                if k not in RL_KEYS:
                    add("R2", where, "不认识的资源定位器 %s（只认 %s；先确认它不指向实例里的对象再加进 RL_KEYS）（%s）"
                        % (show(k), "、".join(sorted(RL_KEYS)), ps))
                else:
                    why = model_ref_problem(x)
                    if why:
                        add("R2", where, "模型选择器只认 {__rl: true, mode: list/id, value: 模型名}：%s（%s）" % (why, ps))
            if k in WEBHOOK_PATH_KEYS and isinstance(x, str) and UUID_RE.search(x):
                add("R2", where, "webhook 路径是 UUID（就是自动生成的 webhookId），在 n8n 里改成可读的路径（%s）" % ps)
            _walk_params(x, p, where, add)
    elif isinstance(v, list):
        for i, x in enumerate(v):
            ps = "/".join(map(str, path + [i]))
            if isinstance(x, dict) and "__rl" in x:
                add("R2", where, "不认识的资源定位器（在列表里，没有参数名）（%s）" % ps)
            _walk_params(x, path + [i], where, add)


def _has_key(v, key):
    if isinstance(v, dict):
        return key in v or any(_has_key(x, key) for x in v.values())
    if isinstance(v, list):
        return any(_has_key(x, key) for x in v)
    return False


def validate_export(wf):
    """按允许名单查一份脱敏后的工作流。返回 [(规则, 锚点, 说明)]，空列表表示形状没问题。
    锚点是用来在文件里找行号的片段（比如 '"name": "节点名"'），可能是 None。说明里不含 ID 值。"""
    probs = []

    def add(rule, anchor, msg):
        probs.append((rule, anchor, msg))

    if not isinstance(wf, dict):
        add("R2", None, "顶层不是对象")
        return probs
    for k in sorted(set(wf) - EXPORT_TOP_KEYS, key=str):
        add("R2", '"%s"' % k, "顶层有不认的字段 %s（只认 %s）" % (show(k), "、".join(sorted(EXPORT_TOP_KEYS))))
    if wf.get("active") is True:
        add("R4", '"active"', "active 为 true（已发布）")
    elif "active" in wf and wf["active"] is not False:
        add("R4", '"active"', "active 不是 false（是%s）" % kind(wf["active"]))
    if wf.get("activeVersionId"):
        add("R4", '"activeVersionId"', "activeVersionId 非空（已发布）")
    ps = wf.get("publicationStatus")
    if isinstance(ps, dict) and ps.get("status") not in (None, "not_published"):
        add("R4", '"publicationStatus"', "publicationStatus 不是 not_published")
    if "pinData" in wf and wf["pinData"] != {}:
        add("R2", '"pinData"', "pinData 不是空对象（固定数据里可能带执行记录的内容）")
    for k in ("name", "description"):
        if k in wf and not isinstance(wf[k], str):
            add("R2", '"%s"' % k, "%s 不是字符串" % k)

    nodes = wf.get("nodes")
    if not isinstance(nodes, list):
        add("R2", '"nodes"', "nodes 不是列表")
        nodes = []
    names = []
    for i, n in enumerate(nodes):
        if not isinstance(n, dict):
            add("R2", '"nodes"', "第 %d 个节点不是对象" % (i + 1))
            continue
        name = n.get("name")
        if not isinstance(name, str) or not name:
            add("R2", '"nodes"', "第 %d 个节点没有名字" % (i + 1))
            where, anchor = "第 %d 个节点" % (i + 1), '"nodes"'
        else:
            names.append(name)
            where, anchor = "节点 %s" % show(name), '"name": %s' % json.dumps(name, ensure_ascii=False)

        def nadd(rule, msg, _w=where, _a=anchor):
            add(rule, _a, "%s：%s" % (_w, msg))

        for k in sorted(set(n) - NODE_KEYS, key=str):
            nadd("R2", "不认的节点字段 %s" % show(k))
        if isinstance(name, str) and name and n.get("id") != node_uuid(name):
            nadd("R2", "节点 id 不是脱敏脚本按节点名算出的值（没走脱敏，或 id 里放了别的东西）")
        t = n.get("type")
        if not isinstance(t, str) or not t:
            nadd("R2", "type 不是字符串")
        tv = n.get("typeVersion")
        if isinstance(tv, bool) or not isinstance(tv, (int, float)):
            nadd("R2", "typeVersion 不是数字")
        pos = n.get("position")
        if not (isinstance(pos, list) and len(pos) == 2
                and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in pos)):
            nadd("R2", "position 不是两个数字")
        for k in ("notes",):
            if k in n and not isinstance(n[k], str):
                nadd("R2", "%s 不是字符串" % k)
        for k in ("disabled", "notesInFlow", "retryOnFail", "alwaysOutputData", "executeOnce", "continueOnFail"):
            if k in n and not isinstance(n[k], bool):
                nadd("R2", "%s 不是布尔" % k)
        for k in ("maxTries", "waitBetweenTries"):
            if k in n and (isinstance(n[k], bool) or not isinstance(n[k], (int, float))):
                nadd("R2", "%s 不是数字" % k)
        if "onError" in n and n["onError"] not in ("stopWorkflow", "continueRegularOutput", "continueErrorOutput"):
            nadd("R2", "onError 不是 n8n 认的三个值之一")
        if "credentials" in n:
            c = n["credentials"]
            if not isinstance(c, dict):
                nadd("R2", "credentials 不是对象，是%s" % kind(c))
            else:
                for ctype, ref in c.items():
                    ok = (isinstance(ref, dict) and set(ref) == {"name"} and isinstance(ref["name"], str)
                          and ref["name"].strip() and not looks_like_n8n_id(ref["name"]))
                    if not ok:
                        nadd("R2", "凭证 %s 只认 {\"name\": 凭证名}（不能带 id、不能是裸值、凭证名不能像 ID）" % show(ctype))
        params = n.get("parameters")
        if not isinstance(params, dict):
            nadd("R2", "parameters 不是对象")
        else:
            _walk_params(params, ["parameters"], where, lambda r, _w, m, _a=anchor: add(r, _a, "%s：%s" % (_w, m)))
            if isinstance(t, str) and t in DATA_TABLE_NODE_TYPES and not _has_key(params, "dataTableId"):
                nadd("R2", "数据表节点没有 dataTableId（表引用只认 {__rl: true, mode: name, value: 表名}）")
    dup = sorted({x for x in names if names.count(x) > 1}, key=str)
    for x in dup:
        add("R2", '"nodes"', "节点名重复：%s" % show(x))

    conns = wf.get("connections")
    nameset = set(names)
    if not isinstance(conns, dict):
        add("R2", '"connections"', "connections 不是对象")
    else:
        for src, outs in conns.items():
            if src not in nameset:
                add("R2", '"connections"', "连线的起点 %s 不是文件里的节点" % show(src))
            if not isinstance(outs, dict):
                add("R2", '"connections"', "连线 %s 的内容不是对象" % show(src))
                continue
            for ctype, groups in outs.items():
                if not (isinstance(ctype, str) and CONN_TYPE_RE.fullmatch(ctype)):
                    add("R2", '"connections"', "连线 %s 的类型不认识：%s" % (show(src), show(ctype)))
                if not isinstance(groups, list):
                    add("R2", '"connections"', "连线 %s 的输出不是列表" % show(src))
                    continue
                for g in groups:
                    if not isinstance(g, list):
                        add("R2", '"connections"', "连线 %s 的输出组不是列表" % show(src))
                        continue
                    for e in g:
                        ok = (isinstance(e, dict) and set(e) == {"node", "type", "index"}
                              and isinstance(e["node"], str) and e["node"] in nameset and isinstance(e["type"], str)
                              and CONN_TYPE_RE.fullmatch(e["type"])
                              and isinstance(e["index"], int) and not isinstance(e["index"], bool))
                        if not ok:
                            add("R2", '"connections"', "连线 %s 里有一条不是 {node: 文件里的节点名, type, index}" % show(src))

    s = wf.get("settings", {})
    if not isinstance(s, dict):
        add("R2", '"settings"', "settings 不是对象")
    else:
        for k, v in s.items():
            if k in SETTINGS_ID_KEYS:
                add("R2", '"%s"' % k, "settings 里有 %s（指向别的工作流的 ID）" % k)
            elif k not in SETTINGS_KEYS:
                add("R2", '"settings"', "settings 里有不认的字段 %s" % show(k))
            elif v is None or not isinstance(v, (str, int, float, bool)):
                add("R2", '"%s"' % k, "settings 的 %s 不是字符串、数字或布尔" % k)
    return probs


# ---------- 脱敏 ----------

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


class Unportable(ValueError):
    """引用了实例里的对象，又没法改成按名字引用；或形状不认识。"""


def literal_of(v):
    """取一个表引用"写死的字面值"：字符串、数字、"=ID"（不带 {{ }} 的表达式按字面值算）、
    资源定位器对象里的 value。取不出来返回 None。"""
    if isinstance(v, bool) or v is None:
        return None
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        return str(int(v)) if v.is_integer() else None
    if isinstance(v, str):
        if v.startswith("="):
            rest = v[1:]
            return None if ("{{" in rest or "}}" in rest) else rest.strip()
        return v.strip()
    if isinstance(v, dict):
        return literal_of(v.get("value"))
    return None


def fix_table_ref(v, tables, where):
    """dataTableId 只输出 {"__rl": true, "mode": "name", "value": 表名}。改不了就抛 Unportable。"""
    if table_ref_problem(v) is None:
        return {"__rl": True, "mode": "name", "value": v["value"]}
    lit = literal_of(v)
    if lit is not None and lit in tables:
        return {"__rl": True, "mode": "name", "value": tables[lit]}
    raise Unportable("%s：dataTableId 的形状不对（%s），值也不是白名单里登记的表 ID，没法改成按表名引用"
                     % (where, table_ref_problem(v)))


def fix_credentials(c, where):
    if not isinstance(c, dict):
        raise Unportable("%s：credentials 不是对象，是%s" % (where, kind(c)))
    out = {}
    for ctype, ref in c.items():
        if isinstance(ref, dict) and isinstance(ref.get("name"), str) and ref["name"].strip():
            out[ctype] = {"name": ref["name"]}
        else:
            raise Unportable("%s：凭证 %s 没有凭证名（是%s），只能是 {\"name\": 凭证名, ...}" % (where, show(ctype), kind(ref)))
    return out


def scrub_value(v, tables, host, where="?"):
    if isinstance(v, dict):
        out = {}
        for k, x in v.items():
            if k in DROP_ANYWHERE:
                continue
            if k in FORBIDDEN_PARAM_KEYS:
                raise Unportable("%s：不允许的字段 %s（%s）" % (where, k, FORBIDDEN_PARAM_KEYS[k]))
            if k in TABLE_REF_KEYS:
                x = fix_table_ref(x, tables, where)
            out[k] = scrub_value(x, tables, host, where)
        return out
    if isinstance(v, list):
        return [scrub_value(x, tables, host, where) for x in v]
    if isinstance(v, str) and host and host.lower() in v.lower():
        return re.sub(re.escape(host), "<instance-host>", v, flags=re.IGNORECASE)
    return v


def sanitize(raw, tables, host):
    wf = raw.get("workflow", raw) if isinstance(raw, dict) else None
    if not isinstance(wf, dict) or not isinstance(wf.get("nodes"), list) or not isinstance(wf.get("connections"), dict):
        raise ValueError("输入里没有 nodes（列表）/ connections（对象），不像工作流")

    out = {}
    for k in KEEP_TOP:
        if k in wf and wf[k] is not None:
            out[k] = wf[k]

    nodes = []
    for i, n in enumerate(wf["nodes"]):
        if not isinstance(n, dict) or not isinstance(n.get("name"), str) or not n["name"]:
            raise Unportable("第 %d 个节点不是对象或没有名字" % (i + 1))
        where = "节点 " + show(n["name"])
        n2 = {k: v for k, v in n.items() if k not in DROP_ANYWHERE}
        n2["id"] = node_uuid(n["name"])
        if "credentials" in n2:
            n2["credentials"] = fix_credentials(n2["credentials"], where)
        n2["parameters"] = scrub_value(n2.get("parameters", {}), tables, host, where)
        nodes.append(n2)
    out["nodes"] = nodes

    out["connections"] = scrub_value(wf["connections"], tables, host, "connections")
    settings = wf.get("settings") or {}
    if not isinstance(settings, dict):
        raise Unportable("settings 不是对象")
    out["settings"] = {k: v for k, v in settings.items() if k not in DROP_SETTINGS}

    if wf.get("nodeGroups"):
        raise Unportable("nodeGroups 不是空的：它的形状没核实过，不知道里面有没有实例 ID")

    out["active"] = False
    out["pinData"] = {}
    return scrub_value(out, tables, host)


def residue(text, out, ids, host):
    """输出文本里还剩多少处白名单 ID / 主机名 / *.app.n8n.cloud（不分大小写，也查 Unicode 规范化之后的文本），
    以及 id 字段（键名是 id 或以 Id 结尾）里有多少个不在白名单里、但像 n8n ID 的 16 位字母数字。返回 (前者, 后者)。"""
    found = 0
    ids_l = {i.lower() for i in ids}
    for view in {text, normalize(text)}:
        low = view.lower()
        if host and host.lower() in low:
            found += 1
        found += sum(1 for i in ids_l if i in low)
        if re.search(r"[a-z0-9-]+\.app\.n8n\.cloud", low):
            found += 1
    return found, len({t for t in id_field_tokens(out) if t.lower() not in ids_l})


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
    except Unportable as e:
        print("引用无法脱敏，未写文件：%s" % e, file=sys.stderr)
        return 2
    except ValueError as e:
        print(str(e), file=sys.stderr)
        return 1

    probs = validate_export(out)
    if probs:
        print("脱敏结果的形状不对，未写文件：", file=sys.stderr)
        for rule, _anchor, msg in probs:
            print("  %s %s" % (rule, msg), file=sys.stderr)
        return 2

    text = json.dumps(out, ensure_ascii=False, indent=2) + "\n"
    left, idlike = residue(text, out, ids, host)
    if left or idlike:
        print("脱敏后仍有残留，未写文件：白名单 ID 或主机名 %d 处，id 字段里像 n8n ID 的 16 位字母数字 %d 个（内容不打印）"
              % (left, idlike), file=sys.stderr)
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
