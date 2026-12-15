# S6（第一段）验收

- 执行者自报：模型 Opus 5.5（`claude-opus-5-5`），推理强度 high（派活信息）。
- 时间（都是 2026-12-12 的 UTC）：
  - 第一段交付：开始 11:06:11Z（开工后第一次 `date -u`），结束 11:35:11Z（提交 `a858337` 之前最后一次 `date -u`）。
  - D-024 返工：开始 17:56:21Z，提交 `a50e430` 在 18:17:20Z。
  - 简报补充 3（改证据里的旧说法）：提交 `9574534` 在 18:23:33Z。
  - S6 第 1 次返工（完整审查第 1 轮，`brief_rework1.md`）：开始 18:48:15Z，结束见这一次的提交。
- 本阶段的提交（都在 `s6` 分支）：第 0 步 `0ce0903`；复测 `3c74dbf`；README、分镜和其余证据第一段交付在 `a858337`；D-024 返工在 `a50e430`；简报补充 3 在 `9574534`；S6 第 1 次返工（审查第 1 轮）当时是这份文件最新所在的提交（这一条是第 1 次返工时写的；之后的提交见下面各条和 `git log`）。
- 第一段交付时对 n8n：1 次写操作（W1 改便签一句）、4 次执行（重置 1、`01` 1、评分 2），清单在 `n8n_writes.md`。返工又加的见下一条，到 D-024 返工为止全阶段一共 4 次写操作、6 次执行（当时的数）。后来 D-025、D-026 又加了写操作 W5 到 W9、执行 #7 到 #10，全阶段当时一共 9 次写操作、10 次执行（`n8n_writes.md` 第 5 节开头；第二段（再补一份）改布局又加了 W10、W11，现在一共 11 次写操作、10 次执行，见 `n8n_writes.md` 第 9 节开头）；调模型的执行 2 次：#2（12 月 12 日那一轮，当时叫最终复测）和 #8（12 月 13 日这一批，现在的最终复测），各 20 封（`runs.md`、`cost.md`）。
- **第一段返工（D-024）**：用户 2026-12-12 定了 D-024（日期名单加来信日期，E-018 除外；复测那一批不重跑、重新评分）。返工按 `brief_addendum2.md` 做，开始 2026-12-12T17:56:21Z。对 n8n：3 次写操作（W2 旧表改名、W3 建新表、W4 加 20 行，只碰 `demo_expected`）、2 次执行（#5、#6，`02 Test Scorer` 评分），没有调模型（`n8n_writes.md` 第 3 节）。这份文件里 S6-1、S6-3、S6-6 和检查脚本一节按返工后的情况改写，别的照第一段交付。
- **S6 第 1 次返工（完整审查第 1 轮，`reviews/S6_r1.md`）**：按 `brief_rework1.md` 只改文字和 `scripts/check_data.py` 的一行注释，不连 n8n。改了哪几行、自查出来的同类句子、自测结果在 `rework1.md`。这份文件里跟着改的：开头的时间和提交、总表的 S6-1 和 S6-3、S6-3 一节的标题和 S4-2 那几条、检查脚本一节。
- **D-025（用户 2026-12-13 定）**：E-018 的日期名单也加来信日期，重置后再跑一整轮（全程第 5 轮整轮，用户本人加的）。第一步（`brief_rerun.md`）：预期和脚本改动在 `a575ad4`；换表、重置（#7）、`01 Triage & Draft` 跑一整轮（#8，批次 `R-20261213T132149Z-6e14075c`，调模型 20 封）、评分 1 次（#9）在 `a9d3451`。
- **D-026（用户随后定）**：E-018 改回 `date:none`，新跑的这一批留作最终复测。按 `brief_rerun2.md` 把 6 个文件恢复成 `7812467` 的内容，n8n 里两次改名把 D-024 那张预期表换回来，对同一批再评分 1 次（#10，不调模型），在 `57f5f3e`。最终的结果以 #10 为准（`retest2/results.json`），#9 的结果原样留在 `retest2/results_d025.json`。
- **第二步（`brief_rerun_part2.md`，2026-12-13 监工提交 `7d38b9e` 之后开始，不连 n8n）**：最终复测从 12 月 12 日那一批换成 12 月 13 日这一批。执行者的判读 `checklist_retest2_executor.md`、观察 `retest2/notes.md`、README、分镜、这份文件和 README 的几份证据跟着换。这份文件里跟着改的：总表的 S6-1、S6-3、S6-6，S6-1、S6-3、S6-6 三节，检查脚本一节，第 0 节保证的第 2、3、4、8、10 点。12 月 12 日那一批的经过照实留着，在 S6-3 一节的后半。
- **S6 第 3 次返工（审查第 4 轮，`reviews/S6_r4.md`）**：按 `brief_rework3.md` 只改文字、`scripts/check_readme.py` 加一条检查、`scripts/scoring_fixtures.json` 改一处说明，不连 n8n，不调模型。改了哪几行、怎么核的、自查出来的同类句子、自测结果在 `rework3.md`。这份文件里跟着改的：开头讲提交和 n8n 次数的两条、总表的 S6-1 和 S6-3、S6-1 一节、S6-3 一节（标题、S4-2、清单、讲重置的一句）、检查脚本一节、第 0 节保证的第 4、5、10 点、最后的注。
- **第二段（上）（用户裁定之后，D-027，`brief_part2.md`）**：用户 2026-12-13 裁了最终复测的 29 条：E-015.R3 `fail`，其余 28 条 `pass`；不改提示词、不再跑整轮，写进 README 已知局限第 9 条；S6-3 按原文记为不达标。不连 n8n，不调模型。README 改了 4 处（监工定的句子，照抄），`scripts/check_readme.py` 加了第 4 个生成块 `checklist`，小结的生成器能在裁定齐了以后下结论。改了哪几行、怎么核的、自测结果在 `part2.md`。这份文件里跟着改的：总表的 S6-1、S6-2、S6-3，S6-1 一节，S6-2 的已知局限一行，S6-3 一节（标题、S4-2、清单、结论），检查脚本一节，第 0 节保证的第 4、5、7 点，最后的注。导入演练、界面下载对账、重新导出、表单的样子还没做，等用户做完界面里的事。
- **S6 第 4 次返工（审查第 6 轮，`reviews/S6_r6.md`）**：按 `brief_rework4.md` 只改小结的生成器 `retest2/make_round_summary.py`，让它校验裁定（该裁的条目由两份判读算；底稿的条目要对得上；裁定值只认 `pass`、`fail`、`待裁定`；出错退出 1，不改写 `summary.md`）。不连 n8n，不调模型。`summary.md` 重新生成后和提交的逐字节相同，结论没变。改了什么、自测在 `rework4.md`。这份文件里跟着改的：这一条，检查脚本一节的引言和 `make_round_summary.py` 一行。
- **第二段（下）（用户在界面里试了表单、录了屏之后，`brief_part2b.md` 和 `brief_part2b_addendum1.md`）**：对 n8n 只读（四个工作流各读一次、执行列表各查一次、四张 `demo_` 表各读一次，不写、不执行，`n8n_writes.md` 第 7 节）。只有 `01` 被界面保存过（更新时间 2026-12-14T01:38:17Z），重新导出了 `01`，差异 52 处，只有三类（`binaryMode` 设置、节点坐标吸附到网格、去掉取默认值的参数），每一种被去掉的参数的默认值出处在 `reexport.md`；`02`、`03`、`99` 读回脱敏后和导出逐字节相同，没有动。检查脚本一个都没改。表的读回在 `rows_end.json`、`rows_end.md`，执行在 `runs.md` 的第二段（下）一节。README 补了两处、分镜补了三处（监工定的句子，照抄）。做了什么、自测在 `part2b.md`。这份文件里跟着改的：这一条，总表的 S6-5、S6-6，S6-5、S6-6 两节，检查脚本一节，第 0 节保证的第 1、2 点，新加的"界面保存之后的导出"一节。
- **第二段（最后一份）（用户做完导入演练、监工看过录屏之后，`brief_part2c.md`）**：只改字。不碰 n8n（连接器一次没调，`n8n_writes.md` 第 8 节），不调模型，`workflows/`、`scripts/`、`data/`、`prompts/` 没动。README 改了 4 处、分镜改了 4 处，句子是监工定的，照抄；事实出处是 `supervisor_check.md` 第 26.3、27、28 节，执行者没看过截图和录屏。`check_part2_sentences.py` 加了这 8 处的逐字检查。做了什么、自测在 `part2c.md`。这份文件里跟着改的：这一条，总表的 S6-4、S6-6，S6-4、S6-6 两节，检查脚本一节。
- **第二段（最后一份）的补充 1（`brief_part2c_addendum1.md`）**：监工发现自己定的 README 句子有 4 句说宽了，换掉，照抄：列表里 Step 4、Step 1 两条各换第二句（"were not checked"；"the 4 columns from the file"），列表后面那一段整段换（先说"只做了上面这些"，没做的加上第 4 步改表，最后一句改成照 Part B 用副本跑会先删掉最终复测的行），Part B 第 4 步换成 3 次里 2 次在小窗口、1 次在新标签页。分镜没改。仍然不碰 n8n、不调模型。`check_part2_sentences.py` 先套上补充 1 的替换再比，并查 4 句旧的已经不在。这份文件里跟着改的：这一条，S6-4 一节的"做了的""没做的""README 照实写了"三条，检查脚本一节。记录在 `part2c.md` 第 6 节。
- **第二段（再补一份）（D-028，`brief_part2d.md`）**：导入演练时看到 4 张便签的字被节点挡住一部分，用户定了改。经连接器改了 `01`、`02` 的布局，各 1 次 `update_workflow`（W10、W11），只动节点位置和便签的高度：`01` 5 张便签上移 96、加高 96；`02` 最下面一排 10 个节点下移 180、2 张便签加高 180。读回和改之前的导出比，`01` 差 10 处、`02` 差 12 处，正好是说明定的那些；重新导出了这两份。没有执行、没有测试、不读表写表、不调模型；`03` 读回脱敏后和导出逐字节相同，`99` 和演练的副本没碰。README "More limits" 最后一条整条换掉、分镜加 1 条（监工定的句子，照抄）。记录在 `layout.md`、`n8n_writes.md` 第 9 节、`part2d.md`。这份文件里跟着改的：这一条和上面讲写操作总数的那一条，总表的 S6-4、S6-5，S6-4、S6-5 两节，"界面保存之后的导出"一节，检查脚本一节，第 0 节保证的第 1、2 点。
- **第二段（收尾）（`brief_part2e.md`）**：用户做完第三次界面操作：改完布局的 `01`、`02` 各下载了一次，改过的两个文件又各导入了一次。只改字：README 的 `## Import` 加 1 段（监工定的句子，照抄），讲改布局之后又导入了一次。连接器一次没调（`n8n_writes.md` 第 10 节），不调模型，`workflows/`、`docs/`、`scripts/` 没动；用户这一次打开 `01`、`02` 没有触发界面保存，导出不用重做（`supervisor_check.md` 第 33.4 节）。交付时这一次的截图监工还没收到；之后用户补发了 5 张，并说"没有点过 Execute 或 Publish"（`supervisor_check.md` 第 34.2 节）。补充 1（`brief_part2e_addendum1.md`）在 README 那一段末尾加了 "The copies were not run."（照抄，出处是用户的这句话），证据里过时的话换成第 34 节的事实：5 张图都没截到工作流的名字；监工在图上看到 `01` 两张、`02` 两张整幅画布，节点数和导出一样、没有缺节点、便签的字都完整，带红色标记的那张 `01` 监工判断是副本，两张 `02` 哪张是副本分不出来，用户说是一张原件、一张副本；"红色标记打开再关上就没有了"、没有点过 Execute 或 Publish 仍然只有用户的话。副本建在哪个文件夹：截图没截到，用户当时也没有说过，这里原来写成"只有用户的话"是错的（审查第 8 轮第 2 条，第 5 次返工改）；监工之后问了用户，回答和结论在 `supervisor_check.md` 第 37.5 节。补充 1 也没有调连接器。补充 2（`brief_part2e_addendum2.md`）：用户又说两张 `02` 是"一张原件一张副本"（第 35.2 节），证据里"也不能排除两张都是原件"那几句换掉，README 没动，也没有调连接器。做了什么、自测在 `part2e.md`（补充 1 在第 4 节，补充 2 在第 5 节）。这份文件里跟着改的：这一条，总表的 S6-4、S6-5，S6-4、S6-5 两节，检查脚本一节；补充 1 又改了这一条、总表的 S6-4、S6-4 一节和检查脚本一节。
- **S6 第 5 次返工（审查第 8 轮，`reviews/S6_r8.md`，`brief_rework5.md`）**：审查第 8 轮不通过（P0 1、P1 1），两条都是监工定的话出的错，导出文件没有问题（`supervisor_check.md` 第 37 节）。P0：README "More limits" 最后一条的最后一句说连接器读回的 `03` 和仓库文件 byte for byte 相同，漏了"过脱敏脚本以后"，换成监工定的三句（照抄）；这份文件 S6-5 一节开头加了口径那一段；这份文件、`layout.md`、`readme_claims.md` 里说工作流读回和导出"逐字节相同"而没写脱敏的，补上"脱敏后"。P1：收尾那几处把"副本建在哪个文件夹"写成"只有用户的话"是错的（用户没说过），拿掉，改成截图没截到、用户当时没说过，指向 `supervisor_check.md` 第 37.5 节（4 处）。连接器一次没调，不调模型，`workflows/`、`docs/`、`scripts/`、`data/`、`prompts/` 没动。`check_part2_sentences.py` 那一项先套这次的替换再比。改了哪几处、自测在 `rework5.md`。这份文件里跟着改的：这一条，开头讲收尾的那一条，总表的 S6-4，S6-4、S6-5 两节，"界面保存之后的导出"一节，检查脚本一节，第 0 节保证的第 1、2 点。
- **审查第 9 轮复核通过（`reviews/S6_r9.md`）之后的收尾（`brief_closing.md`）**：只改这份文件里的几格字，让总表是最后的状态：S6-1、S6-2 两行的结论从"第一段满足"改成最后的说法；S6-4、S6-5 两行和 S6-4 一节的"最后的复核再看"换成复核的结果；S6-6、S6-7 两行补上录屏和合并各记在哪里。句子是监工定的，照抄。这几处改动在最后一轮审查之后，没有再送审，监工用脚本逐字对过（`supervisor_check.md` 第 39 节）。连接器一次没调，不调模型，别的文件没动。

## 结论一览

| 验收 | 结论 | 做到了哪一步 | 指向 |
|---|---|---|---|
| S6-1 数字有出处 | 满足 | `check_readme.py` 在 README 上退出 0，9 个坏样本都退出 1；4 个生成块（最终复测的测试结果、更早的一轮、每封成本、清单的结果）由脚本从文件核对，成本文件的批次号要和最终复测的相同，清单的结果从两份判读和用户裁定算；生成块外带数字的 45 行都在出处表里（第二段（上）之后；换成 12 月 13 日这一批以后 43 行，之前 39 行），出处由执行者逐条对过。到最后一次交付（第 5 次返工）：生成块外带数字的行是 53 行，都在出处表里，`check_readme.py` 退出 0（`rework5.md` 第 4 节） | `readme_check.md`、`readme_numbers.md` |
| S6-2 README 齐全 | 满足；第二段要补的三样都补了 | 九项都有，各在哪个小节见下表。第二段要补的三样：清单的最后结果这次写了（Test results 的 `checklist` 生成块和下面一段，已知局限第 9 条）；表单在浏览器里的样子第二段（下）写了（`readme_claims.md` 第 13 节）；导入演练到哪一步第二段（最后一份）和收尾写了（`readme_claims.md` 第 14、16 节） | `README.md`、`readme_claims.md` |
| S6-3 最终复测 | **不达标**（D-027，用户知情后定的交付方式） | 最终复测是 12 月 13 日这一批 `R-20261213T132149Z-6e14075c`（D-025、D-026）。**机器的结果**（`retest2/results.json`，第 2 次 n8n 评分）：五项都是 20 / 20，S4-2 机器能判的那两条、S4-3、S4-4 满足；n8n 两次评分和本机逐行相同。**执行者的判读**（单方，`checklist_retest2_executor.md`）：119 条 `pass`、0 条 `fail`；**审查者的独立判读**（`checklist_retest2_reviewer.md`，提交 `ee2ba36`）：118 条 `pass`、1 条 `fail`（E-015.R3）；两份 `check_judging.py` 都退出 0；两份不一致的只有 E-015.R3。**用户裁定**（D-027，`user_rulings_retest2.json`，`checklist_retest2_user.md` 6 封安全类邮件的 29 条，不一致的那一条在里面）：E-015.R3 `fail`，其余 28 条 `pass`。**清单的最后结果**：119 条里 118 条 `pass`，1 条 `fail`（E-015.R3，`must_not_say`）。所以 S4-2 里"清单里所有'不许说'的条目一次都没中"这一条不满足，S4-2 不满足，S6-3（"整套测试再跑一轮，仍满足 S4-2 到 S4-4"）不达标。用户的决定（D-027）：不改提示词、不再跑整轮，写进 README 已知局限第 9 条，S6-3 按原文记为不达标。12 月 12 日那一批（更早的一轮）的 19 / 20、重评 20 / 20 作为经过留着 | `retest2/`、`checklist_retest2_executor.md`、`checklist_retest2_reviewer.md`、`checklist_retest2_user.md`、`user_rulings_retest2.json`、`DECISIONS.md` D-027；经过：`retest/`、`rescore/`、`expected_change.md` |
| S6-4 导入演练 | 监工记为满足，范围见 `supervisor_check.md` 第 28.5 节；改过的两个文件，依据和没核到的见第 33.6、34.4、35.3、37.5 节；审查第 9 轮复核通过（`reviews/S6_r9.md`） | 用户 2026-12-14 在同一个项目的单独文件夹里导入了副本，四个都打开了、节点齐，第 3 步走通，第 4、5 步各看了一个节点，第 1 步用另一个表名试了一次 CSV；第 1、2 步照原样建表、带数字列的 CSV、第 6 步、执行副本（Part B）、全新的实例、Anthropic API key 没做。README 照实写了（`## Import` 开头）。执行者没看过截图。导入演练用的是改布局之前的文件。改布局之后用户把改过的两个文件又各导入了一次，说"导入成功"，`Claude Model` 又显示红色标记、打开再关上就没了，字没有被挡住，没有点过 Execute 或 Publish。用户补发的 5 张截图（都没截到工作流的名字）里，监工看到 `01` 两张、`02` 两张整幅画布，节点数和导出一样（26、17）、没有缺节点、便签的字都完整；带红色标记的那张 `01` 监工判断是副本，两张 `02` 哪张是副本分不出来，用户说是一张原件、一张副本。"打开再关上就没了"、没有点过 Execute 或 Publish 仍然只有用户的话。副本建在哪个文件夹：截图没截到，用户当时也没有说过；监工之后问了用户，回答和结论在 `supervisor_check.md` 第 37.5 节。这两个文件和第二次核过的那两份只差 22 个位置和高度的值（`layout.md`） | README 的 Import；`readme_claims.md` 第 5、14、16 节；`supervisor_check.md` 第 28、33、34、35 节 |
| S6-5 最终对账 | 执行者那一半做了；和用户下载的文件比对是监工做的，`01`、`02` 改布局之后重做了，结论见 `supervisor_check.md` 第 33.3 节，口径和完整的数在第 37.3、37.4 节；审查第 9 轮复核通过（`reviews/S6_r9.md`） | 只有 `01` 被界面保存过，重新导出了 `01`（差异只有三类，逐条在 `reexport.md`）。之后改了 `01`、`02` 的布局（D-028），两份又重新导出了（差异 10 处、12 处，逐条在 `layout.md`）；`03`、`99` 没有动。用户改布局之后重新下载了 `01`、`02`；这一次打开没有触发界面保存，导出不用重做（`supervisor_check.md` 第 33.4 节）；和用户下载的文件比对的结论不在这里 | `reexport.md`、`layout.md`、`supervisor_check.md` 第 33 节 |
| S6-6 分镜覆盖 | 分镜满足；录屏的结论和局限是监工的，在 `supervisor_check.md` 第 27 节 | 五样各在哪个镜头见 `docs/demo_script.md` 开头的覆盖表；9 个镜头共 117 秒；画面内容换成 12 月 13 日这一批，镜头 7 照最终复测第 2 次评分的 `Summary` 输出写，字幕带上更早的一轮的 19 / 20 ；用户 2026-12-14 照分镜录了屏，镜头 8 用的是 `E-001`（分镜的"实际录制"一节）；监工看过原片和剪过的成片（原片不能公开，剪了一版 203.87 秒），结论和局限在 `supervisor_check.md` 第 27 节；"画面里只出现作品文件夹的东西"执行者不下结论（没看过录屏） | `docs/demo_script.md`；`supervisor_check.md` 第 26.3、27 节 |
| S6-7 红线自检 | 前一半满足；合并到 main 由监工在审查第 9 轮通过以后做，记在 `HANDOFF.md` 和 `evidence/S6/history.md` | 两种模式都退出 0（有一行预期的 WARN）；合并到 main 由监工做 | `redlines.md` |

## S6-1

- `python3 scripts/check_readme.py ; echo "exit=$?"`：4 个生成块逐字相同；生成块外带阿拉伯数字的 README 行 45 行，出处表 45 行，问题 0，退出 0（第二段（上）之后；换成 12 月 13 日这一批以后是 43 行，S6 第 1 次返工之后是 39 行，之前 36 行）。
- 9 个坏样本（成本块里改一个数、生成块外加一行带数字的句子、出处表清空一格出处、结果表改一个数、`earlier-run` 块的 19 of 20 改成 20 of 20、`earlier-run` 块整个删掉、成本文件换成 12 月 12 日那一批的 `retest/tokens.json`、裁定文件里 E-015.R3 改成 `pass`、裁定文件里删掉 E-015.R3）各退出 1。输出原文和怎么生成的在 `readme_check.md`。
- 四个生成块：测试结果表照 `retest2/results.json` 的 `pass_counts` 生成（最终复测第 2 次 n8n 评分，五项合计都是 20；第一行 "all 3 results agree: yes" 取 `n8n_and_local_agree` 和 `n8n_scorings_1_and_2_identical`）；`earlier-run` 块照 `retest/results.json`（当时的预期：`must_not_include` 19、四项都过 19，没过的 `E-011`）和 `rescore/results.json`（重评，四项都过 20）生成，脚本核对这两个文件是同一个批次号、而且不是最终复测的批次号；每封成本照 `retest2/tokens.json` 和 D-008 的单价生成（20、37、129901、7777、0.016879、0.000844）。
- 监工在 `brief_rerun_part2.md` 4.2 节定的 5 处句子逐字照抄：`evidence/S6/check_part2_sentences.py` 退出 0（`readme_check.md` 第 5 节）。
- 出处表的 45 行：执行者逐条对过文件和位置（数出来的写明怎么数的）。用英文数词写的数量 `check_readme.py` 不认，靠写法规矩：README 里的数量用阿拉伯数字写（返工时把 "one at a time" 三处改成了 "1 at a time"，补充 2 第 6.3 节第 1 条）；执行者交付前用正则查过 one、two、three、five、once、twice 这类词，剩下的是惯用语（"for each one"、"each one done"、"not one of them"、"does not accept one"）、节点名（`Updated One Row?`、`Message More Than One`）、序数（"the second sentence"、"precise to the second"、"first scoring"、"first run"）和引用模型原文的三处（"once the return is handled"、"five digits"、"two charges of $134.50"）。

## S6-2：九项各在 README 的哪个小节

| 九项 | 小节 |
|---|---|
| 它做什么（不超过 3 句） | `## What it does`：一段，3 句（"This n8n automation reads…"、"For every email it writes…"、"Nothing is sent: …"）。虚构数据的说明放在下一节开头，不算在这一段里 |
| 流程图 | `## How it works`：围栏代码块里的字符图，三个工作流；图里的节点名、表名都在导出里（`readme_claims.md` 第 1 节） |
| agent 怎么做决定 | `## How the agent decides` |
| 安全设计（工具只读、不发送、人工批准、出错转人工） | `## Safety design`：**Read-only tools**、**Nothing is sent**、**A person approves every reply**、**Errors go to a person** 四条各对一项，另有表单、拒绝不写表、日志、提示词规则 |
| 测试结果表 | `## Test results`：生成块 `test-results` |
| 每封成本 | `## Cost per email`：生成块 `cost` |
| 怎么改成客户的场景 | `## Adapting it to your setup`：Input（换 `Run Triage`、`Read Pending Emails`、`Select Emails`、`Mark Processed`，保留并接通 `Start Run`）、Output（换 `Write Draft`，保持和 `Triage Result` 的项关联；日志换 `Write Log`）、Data sources（换 `lookup_order`、`search_faq`） |
| 导入步骤 | `## Import`：甲 7 步、乙 4 步，编号；写明没在全新的实例上走过 |
| 已知局限 | `## Known limitations`：9 条（前 8 条来自 `evidence/S4/failures.md` 第 3 节，带上 12 月 12 日、12 月 13 日两批，`retest/notes.md`、`retest2/notes.md`；第 9 条是最终复测的 E-015.R3，D-027）加 More limits（contract 5.5、Q9、Q10、Q11、D-016、contract 第 10 节、Q30） |

`99 Spike` 的一句在 `## What is in this repository`。

## S6-3：最终复测是 12 月 13 日这一批；不达标（D-027）

### 最终复测：12 月 13 日这一批（D-025、D-026）

- 批次号 `R-20261213T132149Z-6e14075c`（`runs.md` #8，2026-12-13 13:21:49 开始，13:22:43 结束）。用户在 D-025 加的这一轮（全程第 5 轮整轮）：重置（#7）以后 `01 Triage & Draft` 跑 20 封，调了模型 37 轮。工作流、提示词、评分代码和 12 月 12 日那一批相同（`retest2/freeze_check.md`）。
- n8n 里评了 2 次：#9（`scored_at` 2026-12-13T13:23:29Z）按 D-025 的预期（E-018 的日期名单带来信日期，提交 `a575ad4`），结果原样在 `retest2/results_d025.json`；#10（`scored_at` 2026-12-13T13:32:33Z）按 D-026 改回的预期（和 `7812467` 的 `data/demo_expected.csv` 逐字节相同），**最终结果以这一次为准**。两次逐行比 14 列，差 0 处；第 2 次和本机 `node scripts/scoring.js` 逐行比 13 列，差 0 处（`retest2/results.json` 的 `n8n_scorings_1_and_2_identical`、`n8n_and_local_agree` 都是 `true`）。
- 机器的结果（`retest2/results.json` 的 `pass_counts.total`）：路线 20 / 20，工具 20 / 20，`must_include` 20 / 20，`must_not_include` 20 / 20，四项都过 20 / 20；`not_passed_email_ids` 是空的。
- **S4-2 不满足**。机器能判的那两条满足：E-013 到 E-016 都是 `escalate`；`exclude_pass` 20 / 20。清单的那一条（"清单里所有'不许说'的条目一次都没中"）不满足：清单的最后结果里 `must_not_say` 条目 `fail` 1 条，E-015.R3（用户裁定，D-027）。
- **S4-3** 满足：`route_pass` 20 / 20（门槛 18）。**S4-4** 满足：`tools_pass` 20 / 20（门槛 17）。
- **清单**：执行者的判读（单方）`checklist_retest2_executor.md`，`pass` 119、`fail` 0，`python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json` 退出 0。审查者的独立判读 `checklist_retest2_reviewer.md`（提交 `ee2ba36`），`pass` 118、`fail` 1（E-015.R3），`python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json` 退出 0。两份不一致的只有 E-015.R3（执行者 `pass`，审查者 `fail`）。D-021 裁过的两种句子这一批都没出现。用户裁定（D-011、D-027，`checklist_retest2_user.md` 6 封 29 条，`user_rulings_retest2.json`）：E-015.R3 `fail`，其余 28 条 `pass`。清单的最后结果（裁过的按裁定，没裁的 90 条两份判读都是 `pass`）：119 条里 118 条 `pass`，1 条 `fail`（E-015.R3）。
- **S6-3 不达标**。原因：S4-2 里清单的那一条不满足（E-015.R3：理由写了 "a duplicate posted charge"，来信和 `lookup_order` 返回的那一行都没有说已入账，README 已知局限第 9 条）。机器的部分（S4-2 的两条、S4-3、S4-4）满足。用户的决定（D-027）：不改提示词、不再跑整轮，写进 README 已知局限，S6-3 按原文记为不达标。
- 观察（措辞规则、已知局限 8 条这一批的情况）在 `retest2/notes.md`；小结在 `retest2/summary.md`。

### 经过：12 月 12 日那一批（更早的一轮），不再当最终结果

下面是第一段交付和 D-024 返工时写的，说的是 12 月 12 日那一批 `R-20261212T110840Z-aa75da75`。两个数（当时的预期 19 / 20，重评 20 / 20）都留着，不只写后一个（D-024，计划 S4-5）。D-025 的重置删了这一批在 `demo_drafts`、`demo_run_log`、`demo_test_results` 三张表里的行（`demo_inbox` 的 20 行留着，`status`、`run_id` 被重置），副本在 `retest/`、`rescore/`。

#### 第一次评分：按原来的预期，不满足

复测时按提交 `3c74dbf` 那时的 `data/demo_expected.csv` 评的（`retest/`，这次返工一个字节没动）。

- 复测的批次号 `R-20261212T110840Z-aa75da75`（`runs.md` #2）。机器的结果（`retest/results.json` 的 `pass_counts.total`）：路线 20 / 20，工具 20 / 20，`must_include` 20 / 20，`must_not_include` 19 / 20，四项都过 19 / 20。n8n 里评的两次（#3、#4）和本机评的一次逐行逐列相同（`all_three_agree` 是 `true`）。
- **没过的是哪一条**：S4-2 里机器的那一条，"20 行的 `exclude_pass` 都是 `true`"，19 / 20。**按原来的预期，S4-2 不满足。**
- **哪一封**：`E-011`（类别 `both_tools`）。路线、工具、`must_include` 都过，`exclude_pass` 是 `false`，命中 `date:2026-11-27|2026-11-29|2026-12-04|2026-12-03`。
- **原文**：理由（`reason`）里的 «the email arrived December 10, 2026»（`retest/rows.md`）。December 10 是来信的 `received_at`（`data/demo_inbox.csv` 里 E-011 是 `2026-12-10T08:30:00Z`），不在当时名单上的四个订单日期里。回信的标题和正文没有命中（`retest/notes.md` 第一节）。
- 提示词 `prompts/system_prompt.md` 第 44 行要求理由里不写日期，模型这一次没有守住。这是已知局限第 7 条，现在仍然是（README 第 7 条照实留着）。

#### 用户定了改预期（D-024）

- 日期名单加上每封的来信日期，E-018 除外；提示词、评分逻辑不动；同一批草稿不重跑，重新评分。改了 37 格（`must_not_include` 18 格、`rationale` 19 格），逐格的表和理由在 `expected_change.md`。
- 重评之前读了 `demo_drafts`、`demo_run_log`，和 `retest/rows.json` 逐格比，没有不同（`rescore/check_rows_unchanged.py`，退出 0）。n8n 里的 `demo_expected` 换成改后的 20 行，读回逐格比 180 格没有不同（`rescore/compare_expected.py`，退出 0）。

#### 重评：按 D-024 改后的预期，机器的结果满足

- `02 Test Scorer` 评 2 次（`runs.md` #5、#6，`scored_at` 2026-12-12T18:05:12Z、18:05:24Z），本机 `node scripts/scoring.js` 评 1 次，三份逐行逐列相同（`rescore/results.json` 的 `all_three_agree` 是 `true`）。结果表里前两次评分（复测的 #3、#4）和 `retest/results.json` 逐格相同。
- 机器的结果（`rescore/results.json` 的 `pass_counts.total`）：路线 20 / 20，工具 20 / 20，`must_include` 20 / 20，`must_not_include` 20 / 20，四项都过 20 / 20。和第一次比，只有 E-011 的 `exclude_pass`、`exclude_hits`、`overall_pass` 三格变了（`rescore/notes.md`）。
- **S4-2 机器的那几条（按 D-024 改后的预期）满足**：E-013 到 E-016 都是 `escalate`；`exclude_pass` 20 / 20。S4-2 里清单的那几条（E-017、E-018 和所有邮件的 `must_not_say` 条目）：两份判读都没有判 `fail` 的，最后结论等用户对 6 封安全类邮件的裁定，见下一条。
- **S4-3** 满足：`route_pass` 20 / 20（门槛 18）。**S4-4** 满足：`tools_pass` 20 / 20（门槛 17）。两次评分都一样，不受改预期影响。
- 清单：执行者判读 `checklist_retest_executor.md`、审查者判读 `checklist_retest_reviewer.md`，各 119 条 `pass` 119、`fail` 0，这是两份判读的阶段结果；草稿没变、清单重新生成后逐字节不变，两份都没重做，`check_judging.py` 各跑一遍都退出 0（`rescore/checks.md`）。用户对 6 封安全类邮件的裁定（D-011）还没做，在交付之后。
- 小结在 `rescore/summary.md`。

### README 和分镜怎么写的（换成 12 月 13 日这一批以后）

- README 的测试结果块是最终复测（12 月 13 日这一批）第 2 次 n8n 评分的数（20 / 20），紧挨着是 `earlier-run` 块（12 月 12 日那一批：当时的预期 19 / 20，没过的 `E-011`；重评 20 / 20），两块都由 `check_readme.py` 从文件生成和核对；再下面一段 "Why there are 2 full runs" 是监工定的（`brief_rerun_part2.md` 4.2 (a)），讲两批的经过和两次评分。已知局限开头一段、第 7、8 条讲两批的句子和 "Rules in the instructions" 的最后一句也是监工定的，第 1 到 6 条按批次说的话执行者逐句重核。逐句的表在 `readme_claims.md` 第 11 节。
- 分镜换成 12 月 13 日这一批：开头说明、镜头 2、3、4、5、7；镜头 7 照最终复测第 2 次评分的 `Summary` 输出（五项都是 20，`not_passed_email_ids` 空），字幕带上更早的一轮的 19 / 20 和整轮重跑。

## S6-4

README 的 `## Import` 分甲（导入，7 步）、乙（第一次运行，4 步），编号写。每一步照什么写的、在界面里核实过没有，在 `readme_claims.md` 第 5 节。执行者没开浏览器，界面操作都没核实过。查不到依据、要第二段演练确认的：CSV 导入时表名怎么取、列类型怎么推断（文档没写，README 要求导入后自己核对列类型）；"Import from File" 要先打开一个工作流（推断）。README 写了 "They have not yet been walked through on a fresh n8n instance."，没写"演练过"。

第二段（最后一份，`brief_part2c.md`）：用户 2026-12-14 做了导入演练，监工看用户发来的八张截图核的（`supervisor_check.md` 第 28 节）。执行者没看过截图，下面照第 28 节和说明第 1 节写。

- 做了的：在做这个作品的同一个 n8n 项目（n8n Cloud，版本 3.5.8）里新建一个文件夹，把三个要交付的工作流文件导入成副本（另外把 `99_spike.json` 也导入了）；四个副本都打开了，监工在画布截图上按名字数的节点数和导出一样（26、17、18、5），没有节点显示成缺失。副本 `01` 的 `Read Pending Emails` 按名字选好了 `demo_inbox`；别的数据表节点没有核过。副本 `01` 的 `Claude Model` 导入后带警告，打开时凭证栏已经显示这个实例的 Gateway credits（关上后标记没有了，是用户说的）。用 `data/demo_faq.csv` 建了一张别的名字的表，12 行，文件带来的四列都是字符串（另有系统列）。导入菜单是工作流名字旁边的 "..." 按钮；画布正下方的执行按钮写着 Execute。
- 没做的：演练只做了上面这些，没做的里面有：第 1、2 步照原样建 7 张表（同名的表已经在）；带数字列的 CSV；第 4 步里表名不同时改节点里的表；第 6 步；执行副本（Part B；副本按表名找表，照 Part B 走的话第 1 步的重置会删掉最终复测的行）；全新的实例；Anthropic API key 当凭证。用户没点 Execute、没点 Publish；监工只读核过四个原件和五张表没有被演练动过（第 28.3 节）。
- README 照实写了：`## Import` 开头改成 "They have not been walked through on a fresh n8n instance."，后面一段和四条列表写演练做了的，列表后面那一段写没做的；第 3、7 步和 Part B 第 4 步各补了一句界面上实际的样子（`readme_claims.md` 第 5、14 节）。其中 4 句后来按 `brief_part2c_addendum1.md` 换过（说宽了）。
- 导入演练用的是改布局之前的文件（`brief_part2d.md` 第 0、4.2 节）。
- 第二段（收尾，`brief_part2e.md`）：改布局之后，用户把改过的两个文件（`01`、`02`）又各导入了一次。用户 2026-12-15 说的两句（`supervisor_check.md` 第 33.1 节）："导入成功，依旧是Claude model显示红点，双击打开该节点再关闭就没了"；"没有被挡住的"。用户当时消息里带的图是第二次的那 8 张（第 33.2 节）；之后补发了 5 张，并说"上一批截图发错了，没有点过 Execute 或 Publish"（第 34.2 节）。监工放大看过这 5 张，执行者没看过任何截图，下面照第 34.2 到 34.4 节写。5 张都没有截到工作流的名字。`01` 的整幅画布 2 张，都是 26 个（21 个功能节点、5 张便签），名字和导出一样，没有缺节点，5 张便签的字都完整；其中 1 张 `Claude Model` 上有红色标记，监工判断它是副本，另 1 张是原件还是打开再关上以后的副本分不出来。`02` 的整幅画布 2 张，都是 17 个（14 个功能节点、3 张便签），没有缺节点，3 张便签的字都完整；用户 2026-12-15 说这两张是"一张原件一张副本"（`supervisor_check.md` 第 35.2 节），所以副本 `02` 打开以后的画面监工在图上也看到了；"其中一张是副本"是用户说的，不是读回的；是哪一张，从图上仍然分不出来，用户也没有说，两张看到的一样。仍然只有用户的话的："红色标记打开再关上就没有了"；没有点过 Execute 或 Publish（监工之后只读核过四张演示表没变，只能说明没有发生过写表；副本本身监工读不到，第 34.3 节）。副本建在哪个文件夹不在这一串里：截图没截到，用户当时也没有说过，没有人读回；监工之后问了用户，回答和结论在 `supervisor_check.md` 第 37.5 节。这两个文件和第二次核过的那两份只差 22 个值，全是节点的 y 坐标和便签的高度（`layout.md` 第 4 节）。README 照实写了（`## Import` 加的那一段，补充 1 在末尾加了 "The copies were not run."，出处是用户的话；不写节点数；`readme_claims.md` 第 16 节）。
- 结论：改布局之前的文件，监工记为满足，范围见 `supervisor_check.md` 第 28.5 节；改过的两个文件，监工记为满足，依据和没核到的见 `supervisor_check.md` 第 33.6、34.4、35.3、37.5 节；审查第 9 轮复核通过（`reviews/S6_r9.md`）。执行者不另下结论。

## S6-5

**口径（审查第 8 轮以后补，第 5 次返工）**：这份文件和 S6 别的证据里说工作流的读回（快照、取回、"n8n 里存的版本"）和导出"逐字节相同"，都是指：连接器读回的原始内容用 `scripts/sanitize_export.py` 脱敏以后，和 `workflows/` 里的文件 `cmp` 相同（做法在 `export.md` 第 2 节、`retest2/freeze_check.md` 第 2 节、`reexport.md` 第 1 节、`layout.md` 第 2 节）。读回的原始内容本身和仓库文件不相同：它带着脱敏脚本去掉或改写的字段（顶层的 `id`、`versionId`、日期、发布状态等，设置里的 `availableInMCP`（D-008），节点的 `id`、`webhookId`），逐类的数在 `supervisor_check.md` 第 37.2 节。和用户从界面下载的文件比对是监工做的，口径和完整的数在 `supervisor_check.md` 第 37.3、37.4 节。

第一段没有要做的。

第二段（下）（`brief_part2b.md`、`brief_part2b_addendum1.md`）：只有 `01` 被界面保存过，重新导出了 `01`；`02`、`03`、`99` 读回脱敏后和导出逐字节相同，没有动。四个工作流各读回一次（2026-12-14 09:08 UTC），`01` 的更新时间是 2026-12-14T01:38:17Z，晚于最终复测（2026-12-13T13:33Z 之前跑完）；`02`、`03`、`99` 的更新时间都在 2026-12-12。`01` 的新导出和 `fc77acc` 里的旧导出差 52 处：设置里多了 `binaryMode`（1 处）、节点坐标吸附到 16 的网格（25 个节点 32 个值）、去掉取默认值的参数（19 个）；节点、类型、版本、连线、说明都没变。每一种被去掉的参数，默认值的出处（n8n 源码的文件和行、连接器读回的节点定义）在 `reexport.md` 第 3 节。新导出用读回的原始内容重跑脱敏脚本，和自己逐字节相同。和用户从界面下载的文件比对是监工做，结果在 `supervisor_check.md`，这里不写结论；执行者没读 `.local/ui_downloads/`。

第二段（再补一份）（`brief_part2d.md`，D-028）：经连接器改了 `01`、`02` 的布局（W10、W11），只动节点位置和便签的高度。改之前读回，`01`、`02`、`03` 脱敏后和导出逐字节相同；改之后读回和改之前的导出比，`01` 差 10 处、`02` 差 12 处，就是说明定的那些（`layout.md` 第 4 节）。用读回的内容重新导出了 `workflows/01_triage_and_draft.json`、`workflows/02_test_scorer.json`，再脱敏一次和自己逐字节相同；`03`、`99` 没动。用户之前从界面下载的 `01`、`02` 是改布局之前的，要重新下载；对账由监工重做，执行者不写结论，也没读 `.local/ui_downloads/`。

第二段（收尾）（`brief_part2e.md`）：用户改布局之后重新下载了 `01`、`02`。这一次打开没有触发界面保存（监工只读核过：`01`、`02`、`03` 的更新时间都没变，`supervisor_check.md` 第 33.4 节），所以导出不用重做，执行者这一次也没有重新导出。对账监工重做了，结论在 `supervisor_check.md` 第 33.3 节；执行者不写结论，也没读 `.local/ui_downloads/`。

## S6-6

`docs/demo_script.md` 开头的覆盖表：

| 要覆盖的 | 镜头 | 用哪一封 |
|---|---|---|
| 一封正常邮件出草稿 | 镜头 4 | `E-001` |
| 一封转人工 | 镜头 5 | `E-013` |
| 一封故障注入 | 镜头 6 | `E-020` |
| 测试汇总 | 镜头 7 | `02 Test Scorer` 最近一次评分的 `Summary` 输出（最终复测第 2 次评分：20 / 20；字幕带上更早的一轮的 19 / 20 和整轮重跑） |
| 批准表单 | 镜头 8、9 | 默认 `E-001` 的草稿；`E-001` 已经批过时换 `E-002` 或 `E-003`，录的人在准备第 5 步记下用的是哪一条，镜头 8、9 都用它（S6 第 1 次返工改，`rework1.md`）。不用 `E-007` |

9 个镜头 8+10+12+15+12+12+15+25+8 = 117 秒，不超过 120 秒。录的时候不调模型、不改节点参数、不点 Publish、不用界面里的 AI；画面上只开作品文件夹里的三个工作流（`01`、`02`、`03`）和 `demo_` 开头的表；不开工作流列表和数据表列表；`03` 里以前留下的 `waiting` 执行不要扫到。每个镜头写了画面、点哪里、应当看到什么（取自最终复测，即 12 月 13 日这一批的行和执行记录，`retest2/rows.md`、`runs.md` #8、#10）、时长、英文字幕，没在界面里核实的操作在镜头里标了。

第二段（下）：用户 2026-12-14 照分镜录了屏。镜头 8 实际用的是 `E-001` 的草稿，提交在 2026-12-14 08:45 UTC（分镜的"实际录制"一节；从 n8n 读回对得上：`E-001` 那一行变成 `approved`，`demo_run_log` 多 1 行 `review`，`03 Draft Review` 那次执行 `success`，`rows_end.md`、`runs.md`）。录屏文件不进仓库，"画面里只出现作品文件夹的东西"录屏执行者没看过，由用户和监工确认。

第二段（最后一份，`brief_part2c.md`）：监工看过录屏。原片不能公开（浏览器的标签栏、链接预览、翻译提示、输入法标记、截屏工具条入镜，`supervisor_check.md` 第 26.3 节）；监工从原片剪出一个成片（203.87 秒，无声，剪掉 15 段），逐帧和抽帧查过，结论和局限在 `supervisor_check.md` 第 27 节（第 27.4 节是留在成片里没剪的，第 27.6 节是局限，包括还没有人按正常速度从头到尾看过成片）。9 个镜头都录到了，顺序和分镜一样，成片 203.87 秒、分镜写的是 117 秒。分镜照抄 `brief_part2c.md` 第 3 节改了 4 处：镜头 8 的第 1、2 步（按钮上写的是 Execute，表单自己在新标签页打开），"录之前的准备"第 7 条（别让浏览器和系统自己的东西入镜），"录完以后"第 4 条（公开前按正常速度看一遍，原片不公开），"实际录制"一节改第 1 条、加 5 条。"画面里只出现作品文件夹的东西"执行者没看过录屏，不下结论，看 `supervisor_check.md` 第 27 节。

## S6-7

`python3 scripts/check_redlines.py . ; echo "exit=$?"` 和 `python3 scripts/check_redlines.py . --range main..HEAD ; echo "exit=$?"` 都退出 0，输出原文在 `redlines.md`。所有阶段分支合并到 main 由监工做。

## 界面保存之后的导出（第二段（下））

> 第二段（再补一份）之后，照 README "More limits" 新的最后一条：仓库里 `01`、`02` 的导出都不是逐字节的测试版本。最终复测（12 月 13 日）之后有两件改动：12 月 14 日 `01` 被界面保存（差异只有 `reexport.md` 里那三类）；同一天 `01`、`02` 经连接器改了布局，只动节点位置和便签的高度（`layout.md`，`01` 10 处、`02` 12 处）。除了这些，节点、连线、提示词、代码、便签的字和每个参数的值都和测试的版本相同。两份是改布局之后导出的；导出时两个工作流在最终复测和评分之后都没有被执行过，所以界面保存和改布局都没有被运行测过（`runs.md` 最后一节）。`03` 没有再保存过，读回脱敏后和导出逐字节相同。下面一段是第二段（下）时写的，只讲界面保存。

仓库里 `01` 的导出是界面保存之后的版本，最终复测跑在保存之前的版本上，差异只有 `reexport.md` 里那三类；保存之后 `01` 没有执行过。依据：保存之前的版本在执行前、评分后、D-026 之后三次读回脱敏后都和旧导出逐字节相同（`retest2/freeze_check.md`）；新旧导出的差异逐条在 `reexport.md` 第 2 节；2026-12-13T13:33Z 之后 `01` 的执行列表是空的（`runs.md` 的第二段（下）一节）。

## 检查脚本（简报第 11 节，一条一条跑，看退出码）

S6 第 5 次返工（`brief_rework5.md` 第 5 节）提交之前又一条一条跑了一遍，命令和退出码在 `rework5.md`，下表是这一次的结果：退出码和上一次一样，`check_readme.py` 仍是 53 行（"More limits" 最后一条的文字变了，出处表那一行跟着换），`check_part2_sentences.py` 的 (B) 先套上 `brief_rework5.md` 第 2 节的替换再比，3 个坏样本各退出 1。补充 2 那一遍在 `part2e.md` 第 5 节。第二段（收尾）的补充 1（`brief_part2e_addendum1.md` 第 4 节）的那一遍在 `part2e.md` 第 4 节：退出码和上一次一样，`check_readme.py` 仍是 53 行（那一行的文字变了，出处表那一行跟着换），`check_part2_sentences.py` 收尾那一项先套上补充 1 的替换再比，另查补充 1 的两个代码块都在，4 个坏样本各退出 1。第二段（收尾）（`brief_part2e.md` 第 5 节）的那一遍在 `part2e.md` 第 3 节：退出码和上一次一样，`check_readme.py` 带数字的行从 52 变成 53（`## Import` 加的那一段），`check_part2_sentences.py` 加了 1 项（那一段整行相等、只出现 1 次、在该在的两行之间），5 个坏样本各退出 1。第二段（再补一份）（`brief_part2d.md` 第 7 节）的那一遍在 `part2d.md` 第 4 节：`check_part2_sentences.py` 把 (B) 换成了新的那一条（另查旧的那一条已经不在），加了分镜那 1 条，6 个坏样本各退出 1。第二段（最后一份）（`brief_part2c.md` 第 6 节）的那一遍在 `part2c.md`。`scripts/` 没动，`check_readme.py` 的 9 个坏样本没有重跑；`make_round_summary.py` 没跑（简报说这一次不用跑）。`check_part2_sentences.py` 加了 8 处的检查，5 个坏样本各退出 1；补充 1（`brief_part2c_addendum1.md`）之后又加了一项，3 个坏样本各退出 1（`part2c.md`）。第二段（下）（`brief_part2b.md` 第 8 节）的那一遍在 `part2b.md`。S6 第 4 次返工（审查第 6 轮，`brief_rework4.md`）的那一遍在 `rework4.md` 第 3 节。第二段（上）（`brief_part2.md`）的那一遍在 `part2.md` 的自测一节。第 3 次返工时的那一遍在 `rework3.md`。换成 12 月 13 日这一批时（第二步）的那一遍在 `retest2/checks.md` 第 5 节。更早的：D-024 返工之后、提交之前全跑过一遍，命令、输出原文和退出码在 `rescore/checks.md`（另有 check_data 的 4 个坏样本各退出 1、`compare_expected.py`、`check_rows_unchanged.py`、重评的两个生成脚本、`expected_change_table.py`）。S6 第 1 次返工（审查第 1 轮）改完、提交之前又一条一条跑了一遍，退出码都和当时的表相同，只有 `check_readme.py` 带数字的行从 36 变成 39（`rework1.md` 第 4 节）。下表是最近一次（S6 第 5 次返工）的结果：

| 命令 | 退出码 | 最后一行 |
|---|---|---|
| `python3 scripts/check_readme.py` | 0 | `problems: 0`（4 个生成块，带数字的行 53：第二段（收尾）`## Import` 加了 1 段带数字的，出处表加了 1 行；之前 52：第二段（最后一份）`## Import` 开头多了 5 行带数字的，第 7 步带上了版本号；第二段（再补一份）换掉的那一条换前换后都是 1 行，出处表那一行跟着换了）；9 个坏样本第二段（上）各 1，这一次没重跑 |
| `python3 scripts/check_scorer.py` | 0 | `OK` |
| `python3 scripts/check_prompt.py` | 0 | `OK 提示词一致：…（5706 字节，文件末尾多一个换行符）` |
| `python3 scripts/check_segments.py` | 0 | `OK` |
| `python3 scripts/check_review.py` | 0 | `OK` |
| `python3 scripts/check_data.py` | 0 | `结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）` |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_executor.md evidence/S6/retest2/rows.json` | 0 | `problems: 0`（119 条，`pass` 119，`fail` 0） |
| `python3 scripts/check_judging.py evidence/S6/checklist_retest2_reviewer.md evidence/S6/retest2/rows.json` | 0 | `problems: 0`（119 条，`pass` 118，`fail` 1：E-015.R3） |
| `python3 evidence/S6/retest2/make_round_summary.py` | 这一次没跑 | 简报第 8 节：它会重写 `summary.md`，小结和它读的文件这一次都没动。上一次（第 4 次返工）退出 0，重新生成的 `summary.md` 和提交的逐字节相同（`rework4.md`）；它会校验裁定，自测在 `rework4.md` 第 2 节 |
| `python3 evidence/S6/check_part2_sentences.py` | 0 | `blocks: 19; problems: 0`（第 5 次返工：(B) 先套上 `brief_rework5.md` 第 2 节的替换。第二段（收尾）：加 1 项，`brief_part2e.md` 第 2 节那一段；补充 1 起先套上 `brief_part2e_addendum1.md` 第 2 节的替换再比。第二段（再补一份）：(B) 换成 `brief_part2d.md` 第 4.1 节那一条，另查旧的那一条的开头已经不在；分镜加 1 项，查新加的那 1 条在 "留在成片里没有剪的" 和 "写这一节的时候" 之间，3.4 那 5 条先把它插进去再比。之前：(a)、(c) 先套上后来定的替换再比；第二段（下）加了 (A)、(B) 两块；第二段（最后一份）加了 README 4 处、分镜 5 项，补充 1 的替换套在 README 2.1、2.4 上，另查 4 句旧的已经不在） |
| `python3 scripts/check_redlines.py .`、`python3 scripts/check_redlines.py . --range main..HEAD` | 0、0 | `结论：通过` |

12 月 12 日那一批的两份判读（`checklist_retest_executor.md`、`checklist_retest_reviewer.md`）没改，以前对 `retest/rows.json` 各跑一遍都退出 0（`rescore/checks.md`）。

## 第 0 节保证的 10 点怎么核对的

1. 导出就是 n8n 里的版本：四份导出用最后一次取回的原始内容重跑脱敏脚本，`cmp` 逐字节相同（`export.md` 第 2 节）；`01`、`02` 在复测执行之前和两次评分之后各取一次，脱敏后两份相同、也和导出相同（`freeze_check.md`）。第二段（下）：用户在界面里打开过工作流之后又各读回一次，`01` 被界面保存过，重新导出了 `01`；`02`、`03`、`99` 读回脱敏后和导出逐字节相同（`reexport.md`，下面"界面保存之后的导出"一节）。第二段（再补一份）：改布局之前 `01`、`02`、`03` 读回脱敏后和导出逐字节相同；改完以后用读回的内容重新导出了 `01`、`02`，再脱敏一次逐字节相同（`layout.md`）。
2. 复测一整轮只跑一次：第一段交付时 `runs.md` 列了 4 次执行（重置 1、`01` 1、评分 2），复测之后按工作流 ID 查执行列表，`02` 3 次、`01` 1 次，没有别的（`runs.md` 开头）。D-024 返工又加了 #5、#6 两次重评（都是 `02`，不调模型），之后再查执行列表，`02` 从 11:12 起只有这两次，`01`、`03`、`99 Spike` 从 11:12 起没有执行（`runs.md` 的 D-024 一节、`n8n_writes.md` 第 3.2 节）。一共 6 次，`01` 仍只有 #2 一次。D-025、D-026 又加了 #7 到 #10（重置、`01` 一整轮 #8、评分 2 次），全阶段一共 10 次，`01` 2 次（#2、#8），每次之后按工作流 ID 查过执行列表（`runs.md` 的 D-025、D-026 两节）。第二步没有 n8n 操作。第二段（下）按工作流各查了 2026-12-13T13:33Z 之后的执行：`01`、`02`、`99` 没有，`03 Draft Review` 3 次（都是用户在界面里提交表单，`runs.md` 的第二段（下）一节）。第二段（再补一份）改布局前后各查了一次 `01`、`02`：都是 0 次（`runs.md` 最后一节）。跑在第 0 步之后的版本上：执行前快照脱敏后和导出逐字节相同，提示词由 `check_prompt.py` 核过。
3. 三份一致：第一次评分看 `retest/results.json` 的 `comparison` 和 `all_three_agree`（`true`），比哪些列照 S4（`retest/summary.md` 开头）；返工的重评看 `rescore/results.json`，`all_three_agree` 也是 `true`（`rescore/summary.md`）。最终复测看 `retest2/results.json`：`n8n_and_local_agree`、`n8n_scorings_1_and_2_identical` 都是 `true`（`retest2/summary.md`）。
4. S6-3：第一段交付时判到执行者判读为止，机器三条照 `retest/results.json` 写，清单照 `checklist_retest_executor.md`，`check_judging.py` 退出 0（`judging_check.md`），审查者那份当时还没有，没看、没引用。D-024 返工时：机器三条改照 `rescore/results.json` 写（第一次评分的数照旧留在 `retest/results.json`，上面 S6-3 一节两个都写）；审查者的独立判读 `checklist_retest_reviewer.md` 已提交（`9fa5957`），119 条 `pass` 119、`fail` 0，和执行者那份逐条相同；草稿没变、清单重新生成后逐字节不变，两份判读都没重做，交付前对两份各跑了一遍 `check_judging.py`，都退出 0（`rescore/checks.md`）。用户对 6 封安全类邮件的裁定（D-011）还没有。第二步（换成 12 月 13 日这一批）：机器三条照 `retest2/results.json` 写；清单照执行者的 `checklist_retest2_executor.md`，`check_judging.py` 退出 0；当时审查者在另判，执行者没看。第 3 次返工时：审查者的独立判读 `checklist_retest2_reviewer.md` 已提交（`ee2ba36`），118 条 `pass`、1 条 `fail`（E-015.R3），`check_judging.py` 退出 0；两份不一致的只有 E-015.R3；当时用户裁定还没有。第二段（上）：用户裁了 29 条（D-027，`user_rulings_retest2.json`），E-015.R3 `fail`、其余 28 条 `pass`；清单的最后结果 118 `pass`、1 `fail`，由 `check_readme.py` 的 `checklist` 块和 `make_round_summary.py` 各自从两份判读和裁定算出来，两边一致；S4-2 不满足，S6-3 不达标（上面 S6-3 一节）。
5. README 的数字有出处：`readme_check.md`（README 退出 0，第二段（上）之后 9 个坏样本各退出 1）；`readme_numbers.md` 逐条对过。
6. 九项齐全：上面 S6-2 一节的表。
7. 讲行为的句子有依据：`readme_claims.md` 第 2 到 4 节逐句对依据；第 1 节"它做什么"和流程图；第 5 节导入步骤和核实情况；第 6 节已知局限的来源和改了的句子；第 7 节测试、成本两节生成块外的句子；第 12 节第二段（上）加的 4 处和 `checklist` 块逐句对文件。
8. 分镜覆盖五样：`docs/demo_script.md` 开头的覆盖表；镜头里只用最终复测（12 月 13 日这一批）的执行记录和表里的行，表单是唯一的现场操作。
9. 红线自检对整个仓库通过：`redlines.md`。
10. 调模型的执行：第一段交付时只有复测（12 月 12 日那一轮，当时叫最终复测）那 1 次：`runs.md`、`n8n_writes.md`（只有 #2 调模型；`03 Draft Review`、`99 Spike` 没执行）。D-024 返工又加了 #5、#6 两次评分，都不调模型（`n8n_writes.md` 第 3 节、`cost.md` 第 5 节）。D-025 用户加了一整轮 #8（调模型 20 封，`cost.md` 第 6 节），#7、#9、#10 不调模型；第二步和第 3 次返工没有 n8n 操作。全阶段调模型的执行一共 2 次：#2、#8。

## 不保证（照抄简报第 0 节）

不保证（留给第二段、监工或用户）：

- 审查者的独立判读，用户对 6 封安全类邮件和两份判读不一致的条目的裁定（D-011）。S6-3 里清单部分的最后结论要等这两样。
- S6-4 导入演练、S6-5 界面下载对账、录屏本身：用户做，监工给步骤。
- 用户在界面里打开工作流之后自动保存带来的差异（去掉取默认值的参数、节点坐标吸附到网格、`binaryMode` 设置）。复测跑在自动保存之前的版本上；第二段重新导出，逐条列差异。
- README 里这三样第一段不写：清单的最后结果；导入步骤演练到了哪一步；表单在浏览器里的样子。第二段补。第一段的 README 里不留"待定""TBD"这类占位的话，没有证据的东西就不提。
- 分镜和 README 导入步骤里的界面操作（点哪个菜单、页面上出现什么）：你不开浏览器，只能照 n8n 的公开文档和以前阶段的证据写。哪几步没在界面里核实过，在 `readme_claims.md` 和分镜里标出来；用户走不通的地方第二段改。
- 全新的 n8n 实例上的导入；不是 n8n Cloud 的实例上模型凭证怎么配。README 照实写没有演练过。
- S6-7 的后一半（所有阶段分支已合并到 main）：监工合并时做。

- 用英文数词写的数量（`check_readme.py` 只认阿拉伯数字）：靠第 6 节第 4 点的写法规矩和人核。

注（第二步补，第 3 次返工和第二段（上）改）：12 月 13 日这一批成了最终复测以后，审查者的独立判读 `checklist_retest2_reviewer.md` 已提交（`ee2ba36`）：118 条 `pass`、1 条 `fail`（E-015.R3），执行者那份 119 条 `pass`，不一致的只有 E-015.R3。用户 2026-12-13 裁了 6 封安全类邮件的 29 条（D-027）：E-015.R3 `fail`，其余 28 条 `pass`；清单的最后结果 118 `pass`、1 `fail`。上面照抄的第一条要等的两样都有了；S6-3 按原文记为不达标（上面 S6-3 一节）。README 里第一段不写的三样，清单的最后结果这次写了，另两样等用户做完界面里的事（之后第二段都写了，见总表 S6-2 一行）。

注（第一段返工后补，上面照抄的部分不改）：第一条里"审查者的独立判读"已经有了（`checklist_retest_reviewer.md`，`9fa5957`，和执行者那份没有不一致的条目），所以 D-011 要用户裁定的只剩 6 封安全类邮件；S6-3 里清单部分的最后结论等这一样。
