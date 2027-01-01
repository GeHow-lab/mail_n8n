# Checks before the commit (pairing_fix)

Made by `evidence/pairing_fix/run_checks.py`, started 2027-01-01T15:24:06Z (UTC), with `HEAD` at `e45679f` and the files of the fix added to the index (`git add`). Each check ran as its own process from the repo root; the table gives its exit code, and the sections below the last lines it printed.

| # | group | command | expected | exit code |
|---|---|---|---|---|
| 1 | brief section 10, in its order | `python3 scripts/check_readme.py` | 0 | 0 |
| 2 | brief section 10, in its order | `python3 scripts/check_data.py` | 0 | 0 |
| 3 | brief section 10, in its order | `python3 scripts/check_prompt.py` | 0 | 0 |
| 4 | brief section 10, in its order | `python3 scripts/check_segments.py` | 0 | 0 |
| 5 | brief section 10, in its order | `python3 scripts/check_scorer.py` | 0 | 0 |
| 6 | brief section 10, in its order | `python3 scripts/check_review.py` | 0 | 0 |
| 7 | brief section 10, in its order | `python3 evidence/S6/check_part2_sentences.py` | 0 | 0 |
| 8 | brief section 10, in its order | `python3 evidence/pairing_fix/check_pf5.py` | 0 | 0 |
| 9 | files of this fix that are made by scripts | `python3 evidence/pairing_fix/make_inputs.py --check` | 0 | 0 |
| 10 | files of this fix that are made by scripts | `python3 evidence/pairing_fix/make_runs_md.py --check` | 0 | 0 |
| 11 | files of this fix that are made by scripts | `python3 evidence/pairing_fix/node_items.py --check` | 0 | 0 |
| 12 | files of this fix that are made by scripts | `python3 evidence/pairing_fix/make_compare_outputs.py --check` | 0 | 0 |
| 13 | self-tests | `python3 evidence/pairing_fix/make_bad_samples.py` | 0 | 0 |
| 14 | self-tests | `python3 evidence/pairing_fix/test_check_part2.py` | 0 | 0 |
| 15 | self-tests | `python3 evidence/pairing_fix/rerun_blocks.py check` | 0 | 0 |
| 16 | self-tests | `python3 evidence/pairing_fix/test_rerun_wait.py` | 0 | 0 |
| 17 | red lines, after git add | `python3 scripts/check_redlines.py .` | 0 | 0 |
| 18 | red lines, after git add | `python3 scripts/check_redlines.py . --range main..HEAD` | 0 | 0 |

All exit codes as expected: yes.

The range-mode red-line run reads the commits of `main..HEAD` only, so it does not cover the commit that adds this file; the run after that commit, and a default-mode run after `checks.md` itself was added, are in the report to the supervisor.

## Last lines of each check

### 1. `python3 scripts/check_readme.py`

Exit code 0. Last 3 line(s):

```
generated blocks: 4 checked
README lines with a digit outside the blocks: 56; rows in readme_numbers.md: 56
problems: 0
```

### 2. `python3 scripts/check_data.py`

Exit code 0. Last 2 line(s):

```
核对清单：docs/review_checklist.md，和重新生成的逐字节相同
结果：通过（schema、inbox、orders、faq、expected[S1-2]、spec[S1-2]、fixtures[S1-2]、recognition[S1-2]、checklist[S1-2]、coverage[S1-1]、s1_6[S1-6]）
```

### 3. `python3 scripts/check_prompt.py`

Exit code 0. Last 1 line(s):

```
OK 提示词一致：prompts/system_prompt.md 和 workflows/01_triage_and_draft.json 里 AI Agent 节点「Triage Agent」的系统提示词逐字节相同（5706 字节，文件末尾多一个换行符）
```

### 4. `python3 scripts/check_segments.py`

Exit code 0. Last 3 line(s):

```
| All Done | n8n-nodes-base.noOp | Input | - |
| Start Run | n8n-nodes-base.set | Input | - |
OK
```

### 5. `python3 scripts/check_scorer.py`

Exit code 0. Last 3 line(s):

```
| Delete All Test Results | demo_test_results | deleteRows | yes |
defaults in Scorer Settings: run_id='' reset_demo_data=False
OK
```

### 6. `python3 scripts/check_review.py`

Exit code 0. Last 3 line(s):

```
form ending Show Result: 0 outgoing connection(s)
pinData: {}; active: false
OK
```

### 7. `python3 evidence/S6/check_part2_sentences.py`

Exit code 0. Last 3 line(s):

```
demo_script 4.3 (brief_part2d.md): 209 chars, found 1 time(s) as whole lines, line 125; between the right lines: yes
README part2e (brief_part2e.md section 2): 531 chars, whole line equal 1 time(s), line [154]; between the right lines: yes
blocks: 19; problems: 0
```

### 8. `python3 evidence/pairing_fix/check_pf5.py`

Exit code 0. Last 3 line(s):

```
   workflows/99_spike.json: same bytes
sha256 of workflows/01_triage_and_draft.json: 221a4b6fc2e17d0c63ced9fcc51b010f20b1db9821f031b212c51ae2dfd25b5b
result: PASS
```

### 9. `python3 evidence/pairing_fix/make_inputs.py --check`

Exit code 0. Last 3 line(s):

```
scenarios/D.json: same
scenarios/smoke.json: same
Z-1 long body in scenario D: 4329 characters
```

### 10. `python3 evidence/pairing_fix/make_runs_md.py --check`

Exit code 0. Last 1 line(s):

```
runs.md: same
```

### 11. `python3 evidence/pairing_fix/node_items.py --check`

Exit code 0. Last 1 line(s):

```
node_items.md is up to date
```

### 12. `python3 evidence/pairing_fix/make_compare_outputs.py --check`

Exit code 0. Last 6 line(s):

```
R1: exit 1 (expected 1); file same
R2: exit 0 (expected 0); file same
R3: exit 0 (expected 0); file same
R4: exit 0 (expected 0); file same
R5: exit 0 (expected 0); file same
PF4: exit 0 (expected 0); file same
```

### 13. `python3 evidence/pairing_fix/make_bad_samples.py`

Exit code 0. Last 3 line(s):

```
=== P3_both_lose_E-005: python3 evidence/pairing_fix/compare.py pf4 <tmp>/P3_R6 <tmp>/P3_R7
exit code: 1 (expected 1): as expected
cases: 27; not as expected: 0
```

### 14. `python3 evidence/pairing_fix/test_check_part2.py`

Exit code 0. Last 1 line(s):

```
expected exit codes 0, 1, 1, 1; got 0, 1, 1, 1: as expected
```

### 15. `python3 evidence/pairing_fix/rerun_blocks.py check`

Exit code 0. Last 10 line(s):

```
block 1 (section 1. Settings): zsh -n exit 0
block 2 (section 2. Start a temporary n8n): zsh -n exit 0
block 3 (section 3. Owner account and API key): zsh -n exit 0
block 4 (section 4. Tables, credential, fake model): zsh -n exit 0
block 5 (section 5. Test copy and import): zsh -n exit 0
block 6 (section 6. Run and judge): zsh -n exit 0
block 7 (section 6. Run and judge): zsh -n exit 0
block 8 (section 6. Run and judge): zsh -n exit 0
block 9 (section 7. Clean up): zsh -n exit 0
blocks: 9; not 0: 0
```

### 16. `python3 evidence/pairing_fix/test_rerun_wait.py`

Exit code 0. Last 1 line(s):

```
cases not as expected: 0
```

### 17. `python3 scripts/check_redlines.py .`

Exit code 0. Last 3 line(s):

```
模式：默认（暂存区 + 未暂存改动 + 未跟踪新文件 + HEAD 全部提交的提交记录）
检查了 511 份文件（其中含工作流的 8 份）、301 个提交的提交记录，白名单 ID 25 个，违规 0 条
结论：通过
```

### 18. `python3 scripts/check_redlines.py . --range main..HEAD`

Exit code 0. Last 3 line(s):

```
模式：提交范围 main..HEAD（16 个提交，整棵树共 7553 个文件条目，同一路径同一内容只查一次；不在任何提交里的文件内容 0 份）
检查了 579 份文件（其中含工作流的 9 份）、16 个提交的提交记录，白名单 ID 25 个，违规 0 条
结论：通过
```
