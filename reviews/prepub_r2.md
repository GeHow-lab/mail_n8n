结论：通过；P0 0，P1 0，P2 0，P3 0
实际模型 `gpt-6.2-sol`，推理强度 `xhigh`。依据是本次 Orca 派工头的 `Configured model=gpt-6.2-sol effort=xhigh`。

本轮复核 `git diff 5f3c7f6..32d6782`。对照 `reviews/prepub_r1.md` 的关闭条件，四条均关闭。样本对照未发现旧版能拦、新版漏拦的回退，受审提交范围未发现新的 P0。

## 第 1 轮四条问题

下表的退出码依次是默认模式和范围模式。仓库样本用 `python3 -B evidence/prepub/gate_samples.py <对应版本的临时脚本路径>` 运行。独立样本用 `python3 -B <临时检查脚本> <临时仓库> --ids <假白名单>`，再加 `--range HEAD` 复查，并从输出确认 R1、R2 或 R4。独立署名样本的三个版本都把例外地址替换成同一个保留域名的假地址。

| 第 1 轮条目 | 实测证据与关闭结论 |
|---|---|
| 1 · P1 · 署名行其余内容 | **关闭。** T11–T15 在两种模式均退出 1。独立重跑确认 T11、T12、T14、T15 报 R2，T13 报 R1。名字位置使用 HTML 实体分隔符的邮箱、用百分号编码分隔点的主机名，也分别报 R1、R2。正常署名 T1、T2 仍是 0/0，正文样本 T3–T5 仍是 1/1。检查前只拿掉合规署名末尾尖括号内的地址。见 `reviews/prepub_r1.md:8–12`、`scripts/check_redlines.py:91–96,422–453`、`evidence/prepub/gate_samples.py:109–140`。 |
| 2 · P1 · 连写邮箱漏拦 | **关闭。** E9、E10 在第一版是 0/0，在 `s6` 和本版都是 1/1，独立重跑均报 R1。单个非示例撇号和引号地址 E1、E7 仍是 1/1；合法示例地址 E2、版本号 E6、两个示例地址连写 E11 均为 0/0。代码逐个检查邮箱分隔符。见 `reviews/prepub_r1.md:14–18`、`scripts/check_redlines.py:60–82,241–246`、`evidence/prepub/gate_samples.py:142–165`。 |
| 3 · P2 · 路径过滤范围 | **关闭。** 原 LF 样本 W1 仍为 1/1，非断行空格、控制字符和零宽空格 W6–W8 由 0/0 变为 1/1，独立重跑均报 R4。`docs/` 和说明文件对照仍是 0/0。实现和记录都明确以 Unicode 类别 Z、C 为过滤范围。见 `reviews/prepub_r1.md:20–24`、`scripts/check_redlines.py:367–372`、`evidence/prepub/gate_samples.py:167–183`、`evidence/prepub/record.md:33`。 |
| 4 · P2 · 输出引用已存在 | **关闭。** 把脚本复制进系统临时目录，只对三个独立的两提交假仓库执行 `python3 -B <临时改写脚本> --repo <临时仓库> --tip main --name <假名字> --email <假邮箱> --utc --out-ref <输出引用> --map <对照表>`。两个输出都是新路径时退出 0，生成新引用和两行对照，新旧末端文件树一致，原分支指向不变。输出引用或对照表各自预先存在时均退出 1，原值或原文件字节保留，没有新对象或另一项输出。代码也用空的预期旧值保护最终的 `update-ref`，并以独占创建模式打开对照表。见 `reviews/prepub_r1.md:26–30`、`.local/prepub/rewrite_identity.py:27–33,77–83`、`evidence/prepub/record.md:59–63`。 |

## 旧版对照与仓库检查

- 用 `git show` 从 `s6`、`5f3c7f6`、`32d6782` 分别取出检查脚本及对应的脱敏辅助脚本，在系统临时目录对照 47 个仓库样本。三版自测依次退出 1、1、0，不符数为 27、9、0，与记录一致。凡 `s6` 或第 1 版在任一模式能拦的样本，本版仍拦。另跑的 22 个合成样本也没有出现旧版报违规而本版放行，包含原文和编码邮箱、署名内的主机名及 ID、异常工作流路径与不合法的工作流 JSON。见 `evidence/prepub/gate_samples.py:41–48,186–200`、`evidence/prepub/record.md:35–39`。
- `PYTHONDONTWRITEBYTECODE=1 python3 scripts/check_redlines.py . --range main` 退出 0，违规 0 条，只有一行关于 27 个历史提交的警告。加 `--strict-history` 退出 1，54 条全是 R1，作者行和提交者行各 27 条。把范围换成 `5f3c7f6..32d6782` 退出 0，两个提交均无违规。上述命令只读仓库，环境变量禁止生成 Python 字节码缓存。见 `evidence/prepub/record.md:41–50`、`DECISIONS.md:397–405`。

本轮的改写验证仅使用合成仓库。真实历史改写的结果应以执行后对实际引用运行的严格检查为准。
