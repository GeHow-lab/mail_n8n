# PF-5: how the fixed `01` differs from `main`

Made by running `python3 evidence/pairing_fix/check_pf5.py` from the repo root (Python 3, standard library). It reads `workflows/01_triage_and_draft.json` at `3f8fbcb` (the `main` this branch started from) with `git show`, counts the 2 old texts, replaces `$('Pre-check').item.json` with `$('Pre-check').first().json` and `$('Triage Result').item.json` with `$('Triage Result').first().json` in the bytes, and compares the result with the file now in the working tree, byte for byte. It also counts the replacements per node, counts `.item` in the fixed file, and compares the other 3 files in `workflows/` with `3f8fbcb`.

Output, as printed:

```
1. in 3f8fbcb:workflows/01_triage_and_draft.json: "$('Pre-check').item.json" 2 times (expected 2), "$('Triage Result').item.json" 11 times (expected 11)
2. base with the 2 replacements == the fixed file, byte for byte: yes (45457 and 45457 bytes)
3. replacements per node: {"Agent Error Result": 1, "Agent Result": 1, "Mark Processed": 1, "Write Log": 10} (expected {"Agent Error Result": 1, "Agent Result": 1, "Mark Processed": 1, "Write Log": 10})
4. '.item' in the fixed file: 0 times (expected 0)
5. other files in workflows/ (at 3f8fbcb: 3, now: 3):
   workflows/02_test_scorer.json: same bytes
   workflows/03_draft_review.json: same bytes
   workflows/99_spike.json: same bytes
sha256 of workflows/01_triage_and_draft.json: 221a4b6fc2e17d0c63ced9fcc51b010f20b1db9821f031b212c51ae2dfd25b5b
result: PASS
```

Exit code: 0.

`git diff --stat main -- workflows/ scripts/ data/ prompts/ docs/review_checklist.md docs/demo_script.md plan.md AGENTS.md CLAUDE.md HANDOFF.md DECISIONS.md SUPERVISOR.md reviews/` printed only `workflows/01_triage_and_draft.json | 26 +++++++++++++-------------` (13 lines changed). Run again for rework 1 (`brief_rework1.md`, 2027-01-01): `check_pf5.py` printed the same lines as above and exited 0; the `git diff --stat` now also lists `reviews/pairing_fix_r1.md` (109 lines added), the review report the supervisor committed in `0e6bdf3`, not a change of the executor; `workflows/01_triage_and_draft.json` still shows the same 26 lines, and `git status` shows no uncommitted change in `workflows/`, `scripts/`, `data/`, `prompts/` or `reviews/`. The full list of files this branch changes or adds is in `acceptance.md` (PF-5).
