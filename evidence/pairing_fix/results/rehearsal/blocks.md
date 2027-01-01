# Rehearsal of RERUN.md from scratch (rework 1)

Done on 2027-01-01 by the executor, as `brief_rework1.md` section 3.2 asks, after the commit `e556491` (sections 1, 2 and 4 of the rework, all checks passing). These executions are not counted for PF-1 to PF-4.

How the blocks were run: each `sh` block of `RERUN.md` was taken out of the file by `python3 evidence/pairing_fix/rerun_blocks.py run <n> --log <file>` and run as it stood at that time with `zsh -e`, from the repository root, with `PF_SETTINGS` pointing at a settings file under `.local/pairing_fix/rerun-2/` (the 8 lines of `RERUN.md` section 1, filled in; not in the repository). The full output of each block is in `.local/pairing_fix/rerun-2/logs/`; below are the exit codes and the lines that matter, with the port numbers left out. `PF_OUT` was `evidence/pairing_fix/results/rehearsal`: the blocks wrote the 6 run folders (`A`, `B`, `C`, `D`, `before20`, `after20`), the 2 test copies and `test_copy_check.md` there. This file and the 5 `compare_output.txt` files were added afterwards (below). The old state file `.local/pairing_fix/state.json` stayed where it was and was not used (last changed 12:54:23 UTC, at R7); the rehearsal used the new `PF_STATE` `.local/pairing_fix/rerun-2/state.json`.

## Before deleting (`brief_rework1.md` section 3.2)

- `.local/pairing_fix/executions/` held the 8 raw execution records `debug1`, `R1` to `R7`; each was read with Python's `json.load` without an error.
- `docker ps -a` and `docker inspect`: the container `n8n-pairing-test` had the label `purpose=pairing_fix`. `docker volume ls` and `docker volume inspect`: the volume `n8n-pairing-test` had the label `purpose=pairing_fix`.
- The other containers (`n8n`, `n8n-rehearsal` and 5 database containers) and volumes (`n8n_data`, `n8n_rehearsal` and 2 database volumes) were only listed by name, before and after.

## The blocks, in the order they ran

| time (UTC) | block | exit code | what it printed (the lines that matter) |
|---|---|---|---|
| 14:18:39 | 9 (section 7, clean up; the old instance) | 0 | `n8n-pairing-test` 3 times (stop, rm, volume rm). Afterwards `docker ps -a` and `docker volume ls` no longer list `n8n-pairing-test`; the other containers and volumes are all still listed |
| 14:18:58 | 1 (settings) | 0 | `settings OK` (the state file did not exist and the chosen port was free, checked with `lsof`) |
| 14:18:58 | 2 (start n8n), attempt 1 | 1 | the volume name and the container id, then nothing: the wait loop ended after about 1 second because `/healthz` already answered 200, and `docker logs ... \| grep 'Version: 3.6.5'` found no line yet. Looked at afterwards: `/healthz` answered 200 while the database migrations were still running; `Version: 3.6.5` came at line 841 of the start log, after the migrations, just before `Editor is now accessible via:` |
| | fix 1 of block 2 | | the wait loop in `RERUN.md` section 2 was changed to try up to 180 times, with a 1-second pause after each try that fails, until the start log has `Editor is now accessible` and `/healthz` answers. `rerun_blocks.py check` then: 9 blocks, `zsh -n` exit 0 |
| 14:19:45 | 9 (clean up; the half-started new instance) | 0 | `n8n-pairing-test` 3 times. Needed because block 2 cannot run again while a container of that name exists |
| 14:19:46 | 1 (settings) | 0 | `settings OK` |
| 14:19:46 | 2 (start n8n), attempt 2 | 0 | `Version: 3.6.5` (at 14:19:54) |
| 14:19:59 | 3 (owner and API key) | 0 | `API key added to the settings file`; the key was not printed |
| 14:20:05 | 4 (tables, credential, fake model) | 0 | 7 tables created (`demo_expected` 20 rows, `demo_orders` 30, `demo_faq` 12 added); credential `Fake Anthropic (pairing test)` created; `make_inputs.py --check`: all 8 files `same`; fake model `listening` on 127.0.0.1 inside the container |
| 14:20:13 | 5 (test copy and import, after) | 0 | differences other than the allowed ones: 0; read back: 26 nodes, problems 0. The copy has the same sha256 as `test_copies/01_after_test_copy.json` |
| 14:20:18 | 6 (scenario A) | 0 | `run A, scenario A, order Z-1 Z-2 Z-3 Z-4`; every email has its own draft and log row and is `processed`; `problems: 0; result: PASS` |
| 14:20:26 | 7 (scenarios B, C, D) | 0 | B (Z-2 Z-1 Z-3 Z-4), C (Z-2 Z-3 Z-4 Z-1), D (Z-1 Z-2 Z-3 Z-4): each `problems: 0; result: PASS` |
| 14:20:36 | 8 (before copy, 20 emails before and after, pf4) | 0 | before copy: differences other than the allowed ones 0, read back problems 0, same sha256 as `test_copies/01_before_test_copy.json`; pf4: 20 rows and 20 rows in each table, `problems: 0; result: PASS` |
| 14:22:02 | 1 (settings), again | 1 | `PF_STATE already exists: use a new file for a new instance`: run once more after the rehearsal, to see that block 1 refuses a state file that is already there |

The 6 executions (A, B, C, D, before20, after20) are in `runs.md`, last section (H1 to H6). Each of the 6 run folders has the 4 files `pf_n8n.py run` saved (`before.json`, `after.json`, `requests.jsonl`, `run.json`). `A`, `B`, `C` and `D` also have a `compare_output.txt` each; before20 and after20 share 1, `PF4/compare_output.txt`, which judges before20 against after20. The `compare_output.txt` files were written after the blocks, from the saved files only, with:

```sh
for s in A B C D; do
  python3 evidence/pairing_fix/compare.py scenario evidence/pairing_fix/results/rehearsal/$s --scenario evidence/pairing_fix/scenarios/$s.json > evidence/pairing_fix/results/rehearsal/$s/compare_output.txt
  echo "exit code: $?" >> evidence/pairing_fix/results/rehearsal/$s/compare_output.txt
done
python3 evidence/pairing_fix/compare.py pf4 evidence/pairing_fix/results/rehearsal/before20 evidence/pairing_fix/results/rehearsal/after20 > evidence/pairing_fix/results/rehearsal/PF4/compare_output.txt
echo "exit code: $?" >> evidence/pairing_fix/results/rehearsal/PF4/compare_output.txt
```

All 5 ended with exit code 0. `Agent Error Result` did not run in any of the 6 executions (`node_runs` in each `run.json`).

## After the rehearsal (rework 2)

The end of block 2 was changed once more (review round 2, P1-1): when the 180 tries run out, the block prints a message and ends with exit code 1, where before it went on to the version line. Block 2 in this version was not run on a container. It was checked with `python3 evidence/pairing_fix/rerun_blocks.py check` (9 blocks, `zsh -n` exit 0) and with `python3 evidence/pairing_fix/test_rerun_wait.py` (4 cases with stand-ins for `docker`, `curl` and `sleep`; `results/rerun_wait_test.txt`). Blocks 1 and 3 to 9 were not changed.

## Not rehearsed as written

- The sentence in `RERUN.md` section 6 "Scenario A run on the version before the fix exits 1 and shows the mix-up": no block runs it; the rehearsal did not run scenario A on the version before the fix. The evidence for it is still R1 (`results/R1/compare_output.txt`).
- Block 1's other refusal, "the port is in use": not tried (only the existing state file was tried, at 14:22:02).
- Block 9 at the end: not run, because the brief asks to leave the new instance running. It did run twice at the start (14:18:39 and 14:19:45), as written.
- Block 2 as it stands after rework 2: not run on a container (section above).
- The self-test line `python3 evidence/pairing_fix/make_bad_samples.py` is not a block; it was run as a delivery check (`checks.md`), exit 0.

After the blocks, one more key was made on the new instance for the supervisor (read-only, 8 read scopes; `writes.md`). That step is not in `RERUN.md`.
