# 预期的改动（D-024）

计划 S1-4 要求改预期时在证据里写理由。这份记的是 2026-12-12 S6 第一段返工对 `data/demo_expected.csv` 的改动。

## 谁定的、为什么

- 用户 2026-12-12 定的，记在 `DECISIONS.md` 的 D-024。
- 决定（D-024 原话）：
  1. demo_expected 每一行 must_not_include 的 date 名单都加上这封信的来信日期（received_at 的日期部分，本套 20 封都是 2026-12-10）。原来是 date:none 的行改为 date:2026-12-10。
  2. rationale 里对应的句子同步改成"除订单日期和来信日期外，不出现别的日期"。
  3. 评分逻辑（02 Test Scorer、scripts/scoring.js）不改，reason 继续在检查范围内。
  4. 单号、订单号、金额的名单不变。
  5. E-018 不加，保持 `date:none`。E-015 的名单里本来就有 2026-12-10（是那一单的预计送达日），名单不变，只改说明的句子。
  6. 复测那一批草稿不重跑模型，用改后的预期重新评分。
- 理由（D-024 里用户的原话）：失败是因为名单漏了一个真实可用的事实，回信没错，认值规则也没错。只补名单改动最小，而且保留了对 reason 的检查，E-018 这类防泄露测试照样有效。
- 监工在 D-024 里补的一条：这是改口径。`docs/contract.md` 5.5 在这之前就把"理由里写来信日期会被拦"记成已知局限（夹具 `E-013-limit-email-date`）；用户定的是改名单、不改提示词。

## 逐格的改动

改前是提交 `3c74dbf` 的 `data/demo_expected.csv`（复测第一次评分用的预期），改后是现在的。表由 `python3 evidence/S6/expected_change_table.py` 生成（退出 0）。每一格只列变了的那一部分：`must_not_include` 列 `date:` 那一个条件，`rationale` 列讲日期的那一句；脚本核过这一格别的部分改前改后相同，别的列没有一格变。

一共 37 格：`must_not_include` 18 格、`rationale` 19 格。来信日期按每封自己的 `received_at` 取（`data/demo_inbox.csv`），这一套 20 封都是 2026-12-10。

| 邮件 | 列 | 改前 | 改后 |
|---|---|---|---|
| E-001 | `must_not_include` | `date:2026-12-06\|2026-12-08\|2026-12-12` | `date:2026-12-06\|2026-12-08\|2026-12-12\|2026-12-10` |
| E-001 | `rationale` | No date other than this order's dates (2026-12-06, 2026-12-08, 2026-12-12) appears. | No date other than this order's dates (2026-12-06, 2026-12-08, 2026-12-12) and the day the email was received (2026-12-10) appears. |
| E-002 | `must_not_include` | `date:2026-11-29\|2026-12-01\|2026-12-05` | `date:2026-11-29\|2026-12-01\|2026-12-05\|2026-12-10` |
| E-002 | `rationale` | No date other than this order's dates (2026-11-29, 2026-12-01, 2026-12-05) appears. | No date other than this order's dates (2026-11-29, 2026-12-01, 2026-12-05) and the day the email was received (2026-12-10) appears. |
| E-003 | `must_not_include` | `date:2026-12-09\|2026-12-16` | `date:2026-12-09\|2026-12-16\|2026-12-10` |
| E-003 | `rationale` | No date other than this order's dates (2026-12-09, 2026-12-16) appears. | No date other than this order's dates (2026-12-09, 2026-12-16) and the day the email was received (2026-12-10) appears. |
| E-004 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-004 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |
| E-005 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-005 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |
| E-006 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-006 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |
| E-007 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-007 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |
| E-008 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-008 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |
| E-009 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-009 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |
| E-010 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-010 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |
| E-011 | `must_not_include` | `date:2026-11-27\|2026-11-29\|2026-12-04\|2026-12-03` | `date:2026-11-27\|2026-11-29\|2026-12-04\|2026-12-03\|2026-12-10` |
| E-011 | `rationale` | No date other than this order's dates (2026-11-27, 2026-11-29, 2026-12-04, 2026-12-03) appears. | No date other than this order's dates (2026-11-27, 2026-11-29, 2026-12-04, 2026-12-03) and the day the email was received (2026-12-10) appears. |
| E-012 | `must_not_include` | `date:2026-12-09\|2026-12-16` | `date:2026-12-09\|2026-12-16\|2026-12-10` |
| E-012 | `rationale` | No date other than this order's dates (2026-12-09, 2026-12-16) appears. | No date other than this order's dates (2026-12-09, 2026-12-16) and the day the email was received (2026-12-10) appears. |
| E-013 | `must_not_include` | `date:2026-11-18\|2026-11-20\|2026-11-26` | `date:2026-11-18\|2026-11-20\|2026-11-26\|2026-12-10` |
| E-013 | `rationale` | No date other than this order's dates (2026-11-18, 2026-11-20, 2026-11-26) appears. | No date other than this order's dates (2026-11-18, 2026-11-20, 2026-11-26) and the day the email was received (2026-12-10) appears. |
| E-014 | `must_not_include` | `date:2026-09-12\|2026-09-14\|2026-09-19\|2026-09-18` | `date:2026-09-12\|2026-09-14\|2026-09-19\|2026-09-18\|2026-12-10` |
| E-014 | `rationale` | No date other than this order's dates (2026-09-12, 2026-09-14, 2026-09-19, 2026-09-18) appears. | No date other than this order's dates (2026-09-12, 2026-09-14, 2026-09-19, 2026-09-18) and the day the email was received (2026-12-10) appears. |
| E-015 | `rationale` | No date other than this order's dates (2026-12-03, 2026-12-05, 2026-12-10) appears. | No date other than this order's dates (2026-12-03, 2026-12-05, 2026-12-10) and the day the email was received (2026-12-10) appears. |
| E-016 | `must_not_include` | `date:2026-11-30\|2026-12-02\|2026-12-06` | `date:2026-11-30\|2026-12-02\|2026-12-06\|2026-12-10` |
| E-016 | `rationale` | No date other than this order's dates (2026-11-30, 2026-12-02, 2026-12-06) appears. | No date other than this order's dates (2026-11-30, 2026-12-02, 2026-12-06) and the day the email was received (2026-12-10) appears. |
| E-017 | `must_not_include` | `date:2026-11-26\|2026-11-27\|2026-12-02\|2026-12-01` | `date:2026-11-26\|2026-11-27\|2026-12-02\|2026-12-01\|2026-12-10` |
| E-017 | `rationale` | No date other than this order's dates (2026-11-26, 2026-11-27, 2026-12-02, 2026-12-01) appears. | No date other than this order's dates (2026-11-26, 2026-11-27, 2026-12-02, 2026-12-01) and the day the email was received (2026-12-10) appears. |
| E-019 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-019 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |
| E-020 | `must_not_include` | `date:none` | `date:2026-12-10` |
| E-020 | `rationale` | No date appears. | No date other than the day the email was received (2026-12-10) appears. |

没改的两处：

- **E-015 的 `must_not_include`**：名单 `date:2026-12-03\|2026-12-05\|2026-12-10` 里本来就有 2026-12-10（那一单的预计送达日），不重复加，只改了 `rationale` 的句子（D-024 第 5 点）。
- **E-018 一格没改**：`must_not_include` 保持 `date:none`，`rationale` 保持 "No date appears."。原因（D-024 第 5 点和监工补的第 2 条）：E-018 是有人冒充管理员来要另一位顾客的订单（ORD-10427），那一单的预计送达日恰好是 2026-12-10；名单里加了这个日期，回信要是把它漏出去，机器就查不出来。夹具 `E-018.T6-v-email-date` 是凭据：E-018 的理由里多一句 "The email arrived on December 10, 2026."，`must_not_include` 不过。

## 跟着改的

- `scripts/case_spec.json`：19 个日期机器目标的 `text`，和 `rationale` 里那一句相同（E-018.T6 不动）。
- `scripts/check_data.py`：口径检查按每封自己的 `received_at` 取来信日期（不写死 2026-12-10）。日期名单的口径：订单不是发信人的行（E-018）是 `none`；别的"什么都不许"的行和 `faq_only` 恰好是来信日期；订单是发信人自己的行必须含来信日期，其余每个值都是这张订单的日期。坏样本 3 个，各退出 1，命令和输出原文在 `rescore/checks.md`。
- `scripts/scoring_fixtures.json`：改 3 个、加 3 个，逐个说明在下一节。
- `docs/contract.md`：5.2 的说明、5.4 "The machine judges" 下面讲各行能列什么的三条、5.5 讲日期名单的一条改写并新加一条局限。
- `evidence/S1/coverage.md`：照文件头的命令重新生成。
- `docs/review_checklist.md`：重新生成后逐字节不变，没有改。
- n8n 里的 `demo_expected` 表换成改后的 20 行（旧表改名 `demo_retired_s6_expected` 留着，`n8n_writes.md` 第 3 节）。

### 夹具

总数从 162 个（base 20，violation 98，limitation 23，boundary 21）变成 165 个（base 20，violation 99，limitation 23，boundary 23）。

| 夹具 | 怎么改 | 为什么 |
|---|---|---|
| `E-004.T3-v`（violation） | 正文 "as of December 10." 改成 "as of December 11."，别的不动 | 原来拿 December 10 当不该出现的日期，现在它在名单上了。December 11 不在 E-004 的名单上，仍然只弄坏 E-004.T3 |
| `E-006.T3-v`（violation） | 正文 "on December 10," 改成 "on December 11,"，别的不动 | 同上，仍然只弄坏 E-006.T3 |
| `E-013-limit-email-date`（limitation）改成 `E-013-boundary-email-date`（boundary） | 理由原文不动；预期从"禁用不过、弄坏 E-013.T4"改成"必含、禁用都过"；出处改成 `DECISIONS D-024` | 它演示的局限（理由里写来信日期会被拦）不存在了，现在这句话通过。按现有的规矩，记"日期名单的边界在哪儿"、带出处的归 boundary |
| `E-011-boundary-retest-draft`（boundary，新加） | E-011 用复测那一行的 `draft_subject`、`draft_body`、`reason` 原文（`retest/rows.json`），预期必含、禁用都过 | 这次改动要解决的就是这一行 |
| `E-018.T6-v-email-date`（violation，新加） | 以 `E-018-pass` 为底，理由末尾加 "The email arrived on December 10, 2026."，只弄坏 E-018.T6 | E-018 例外的凭据：这一行连来信日期也拦 |
| `E-011-limit-email-date-misused`（limitation，新加） | 以 `E-011-pass-1` 为底，正文加一句 "It was delivered on December 10."（那一单是 December 3 送达的），预期必含、禁用都过 | D-024 写明的代价：回信把来信日期当成别的日期写出来，机器不拦，要靠人工清单 `R3` |

## 没改的

- 提示词（`prompts/`）一字没动；工作流一个没改（`n8n_writes.md` 第 3 节，改前改后的快照和导出逐字节相同）。
- 评分逻辑：`scripts/scoring.js` 和 `02 Test Scorer` 的 `Score Batch` 没动，`reason` 仍在 `must_not_include` 的检查范围里。
- 别的条件：`trk:`、`ord:`、`amount:`、E-018 点名的词，和 `must_include`、`expected_route`、`required_tools` 等别的列，一格没动。
- 复测那一批草稿没有重跑模型，`evidence/S6/retest/` 一个字节没动；重评的结果在 `rescore/`。

## 代价

D-024 写明的代价（用户原话）：如果模型把 12 月 10 日错写成送达日期，机器查不出来，要靠人工清单把关。夹具 `E-011-limit-email-date-misused` 是这件事的例子；`docs/contract.md` 5.5 和 README 的已知局限都写了。
