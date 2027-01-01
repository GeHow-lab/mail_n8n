# Writes to the temporary n8n and to docker (pairing_fix)

Every write, in time order (UTC), taken from the local operations log (`pf_n8n.py` appends to it; the first 4 lines were written by hand). Tables, workflows and executions are named, not given by id. The owner account, its password and the 2 API keys are only in `.local/pairing_fix/` (not in the repository). Nothing was written to the containers `n8n` and `n8n-rehearsal` or their volumes, and no other container, volume, network or image was created, changed or deleted; no image was pulled or built.

## Docker

- 12:37:17 `docker volume create --label purpose=pairing_fix n8n-pairing-test`
- 12:37:17 `docker run -d --pull=never --name n8n-pairing-test --label purpose=pairing_fix -p 127.0.0.1:<port>:5678 -v n8n-pairing-test:/home/node/.n8n <env, see env.md> n8nio/n8n:3.6.5` (no `--restart`)
- 12:45:59 `docker exec n8n-pairing-test mkdir -p /home/node/pairing`; `docker cp` of `fake_model.js`, `answers_4.json` and `answers_20.json` into that folder; `docker exec -d n8n-pairing-test node /home/node/pairing/fake_model.js ...` (the fake model, listening on 127.0.0.1 inside the container only). The fake model appends 1 line per request to `/home/node/pairing/requests.jsonl` in the container.
- Other docker commands used were reads: `docker ps -a`, `docker images`, `docker volume ls`, `docker logs n8n-pairing-test`, `docker exec n8n-pairing-test` with `cat`, `tail`, `grep`, `sed`, `ls`, `which`, `node --version`, `n8n --version` (reading n8n's own source files and the fake model's log). No `stop`, `start`, `rm`, `volume rm`, `prune`, `pull`, `build` or network command was run.

## n8n (REST and public API of the temporary n8n)

| time (UTC) | write |
|---|---|
| 12:38:57 | owner account set up (`POST /rest/owner/setup`; a fake `example.com` address) |
| 12:40:18 | 2 API keys created (`POST /rest/api-keys`): one for the scripts (16 scopes), one read-only for the supervisor (8 read scopes; a write with it was refused, HTTP 403) |
| 12:45:45 | POST /data-tables name=demo_inbox (8 columns) |
| 12:45:45 | POST /data-tables name=demo_expected (9 columns) |
| 12:45:45 | POST /data-tables/<demo_expected>/rows (20 rows from data/demo_expected.csv) |
| 12:45:45 | POST /data-tables name=demo_orders (11 columns) |
| 12:45:45 | POST /data-tables/<demo_orders>/rows (30 rows from data/demo_orders.csv) |
| 12:45:45 | POST /data-tables name=demo_faq (4 columns) |
| 12:45:45 | POST /data-tables/<demo_faq>/rows (12 rows from data/demo_faq.csv) |
| 12:45:45 | POST /data-tables name=demo_drafts (11 columns) |
| 12:45:45 | POST /data-tables name=demo_run_log (15 columns) |
| 12:45:45 | POST /data-tables name=demo_test_results (15 columns) |
| 12:45:58 | POST /credentials name='Fake Anthropic (pairing test)' type=anthropicApi (fake key, Base URL = fake model in the container) |
| 12:46:05 | POST /rest/workflows name='01 Triage & Draft [pairing test: before fix, 3f8fbcb]' from 01_before_test_copy.json in its earlier form, with `"id": null` in the credential reference (`test_copy_check.md`, last section); not published, active false |
| 12:46:33 | debug1: DELETE rows/clear demo_drafts (0 rows deleted) |
| 12:46:33 | debug1: DELETE rows/clear demo_run_log (0 rows deleted) |
| 12:46:33 | debug1: DELETE rows/clear demo_inbox (0 rows deleted) |
| 12:46:33 | debug1: POST rows demo_inbox (1 rows from smoke.json) |
| 12:46:34 | debug1: POST /rest/workflows/<before>/run (manual execution from Run Triage) |
| 12:46:35 | debug1: execution finished with status success |
| 12:48:16 | R1: DELETE rows/clear demo_drafts (1 rows deleted) |
| 12:48:16 | R1: DELETE rows/clear demo_run_log (1 rows deleted) |
| 12:48:16 | R1: DELETE rows/clear demo_inbox (1 rows deleted) |
| 12:48:16 | R1: POST rows demo_inbox (4 rows from A.json) |
| 12:48:17 | R1: POST /rest/workflows/<before>/run (manual execution from Run Triage) |
| 12:48:18 | R1: execution finished with status success |
| 12:48:28 | R6: DELETE rows/clear demo_drafts (4 rows deleted) |
| 12:48:28 | R6: DELETE rows/clear demo_run_log (4 rows deleted) |
| 12:48:28 | R6: DELETE rows/clear demo_inbox (4 rows deleted) |
| 12:48:28 | R6: POST rows demo_inbox (20 rows from inbox_20.json) |
| 12:48:29 | R6: POST /rest/workflows/<before>/run (manual execution from Run Triage) |
| 12:48:31 | R6: execution finished with status success |
| 12:52:00 | POST /rest/workflows name='01 Triage & Draft [pairing test: after fix]' from 01_after_test_copy.json (not published, active false) |
| 12:52:20 | R2: DELETE rows/clear demo_drafts (20 rows deleted) |
| 12:52:20 | R2: DELETE rows/clear demo_run_log (20 rows deleted) |
| 12:52:20 | R2: DELETE rows/clear demo_inbox (20 rows deleted) |
| 12:52:20 | R2: POST rows demo_inbox (4 rows from A.json) |
| 12:52:21 | R2: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 12:52:22 | R2: execution finished with status success |
| 12:52:22 | R3: DELETE rows/clear demo_drafts (4 rows deleted) |
| 12:52:22 | R3: DELETE rows/clear demo_run_log (4 rows deleted) |
| 12:52:22 | R3: DELETE rows/clear demo_inbox (4 rows deleted) |
| 12:52:22 | R3: POST rows demo_inbox (4 rows from B.json) |
| 12:52:22 | R3: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 12:52:23 | R3: execution finished with status success |
| 12:52:24 | R4: DELETE rows/clear demo_drafts (4 rows deleted) |
| 12:52:24 | R4: DELETE rows/clear demo_run_log (4 rows deleted) |
| 12:52:24 | R4: DELETE rows/clear demo_inbox (4 rows deleted) |
| 12:52:24 | R4: POST rows demo_inbox (4 rows from C.json) |
| 12:52:24 | R4: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 12:52:25 | R4: execution finished with status success |
| 12:52:25 | R5: DELETE rows/clear demo_drafts (4 rows deleted) |
| 12:52:25 | R5: DELETE rows/clear demo_run_log (4 rows deleted) |
| 12:52:25 | R5: DELETE rows/clear demo_inbox (4 rows deleted) |
| 12:52:25 | R5: POST rows demo_inbox (4 rows from D.json) |
| 12:52:26 | R5: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 12:52:27 | R5: execution finished with status success |
| 12:52:34 | R7 attempt 1: DELETE rows/clear demo_drafts (4 rows deleted) |
| 12:52:34 | R7 attempt 1: DELETE rows/clear demo_run_log (4 rows deleted) |
| 12:52:34 | R7 attempt 1: DELETE rows/clear demo_inbox (4 rows deleted) |
| 12:52:34 | R7 attempt 1: POST rows demo_inbox (20 rows from inbox_20.json) |
| 12:52:34 | R7 attempt 1: POST /rest/login returned HTTP 429 (at most 5 logins per minute per account); no execution was started. Noted in the log at 12:52:59 |
| 12:54:23 | R7: DELETE rows/clear demo_drafts (0 rows deleted) |
| 12:54:23 | R7: DELETE rows/clear demo_run_log (0 rows deleted) |
| 12:54:23 | R7: DELETE rows/clear demo_inbox (20 rows deleted) |
| 12:54:23 | R7: POST rows demo_inbox (20 rows from inbox_20.json) |
| 12:54:23 | R7: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 12:54:25 | R7: execution finished with status success |

Row deletions: only the rows of `demo_drafts`, `demo_run_log` and `demo_inbox`, always before an execution (brief.md section 8, point 8); the numbers deleted are in the lines above. `demo_orders`, `demo_faq`, `demo_expected` and `demo_test_results` were written only when they were created. 2 workflows were created, none was published or activated, none was changed after it was created, none was deleted. 1 credential was created (fake key, Base URL of the fake model). Executions: 8, all manual (`runs.md`).

## Rework 1: rehearsal of RERUN.md (2027-01-01, 14:18 to 14:22 UTC)

What the rehearsal deleted and created (`brief_rework1.md` section 3.2). The blocks and their exit codes are in `results/rehearsal/blocks.md`; the n8n writes below are taken from the new local operations log `.local/pairing_fix/rerun-2/ops_log.md` (block 3 and the supervisor's key were written by hand from the times the commands printed).

### Docker

- 14:18:39 block 9 (`RERUN.md` section 7), after checking the 8 raw records and the names and labels: `docker stop n8n-pairing-test`, `docker rm n8n-pairing-test`, `docker volume rm n8n-pairing-test`. **Deleted: the first instance (container and volume `n8n-pairing-test`), with its workflows, tables and the executions debug1 and R1 to R7.** The raw records of those executions stay in `.local/pairing_fix/executions/`.
- 14:18:58 block 2, attempt 1: `docker volume create --label purpose=pairing_fix n8n-pairing-test`, `docker run -d --pull=never --name n8n-pairing-test --label purpose=pairing_fix -p 127.0.0.1:<port>:5678 -v n8n-pairing-test:/home/node/.n8n <env, see env.md> n8nio/n8n:3.6.5`. The block ended with exit code 1 before n8n was ready (`results/rehearsal/blocks.md`); nothing was written to that n8n.
- 14:19:45 block 9 again: stop, rm and volume rm of that half-started container and its volume. **Deleted: the new container and volume of attempt 1** (empty n8n, no account, no data).
- 14:19:46 block 2, attempt 2: the same `docker volume create` and `docker run`. **Created: the rehearsal instance (container and volume `n8n-pairing-test`, label `purpose=pairing_fix`)**, left running when rework 1 was delivered.
- 14:20:05 block 4, `pf_n8n.py fake-model-start`: `docker exec n8n-pairing-test mkdir -p /home/node/pairing`; `docker cp` of `fake_model.js`, `answers_4.json` and `answers_20.json`; `docker exec -d n8n-pairing-test node /home/node/pairing/fake_model.js ...` (listening on 127.0.0.1 inside the container only).
- Reads: `docker ps -a`, `docker volume ls`, `docker inspect` and `docker volume inspect` of `n8n-pairing-test` only, `docker logs n8n-pairing-test` (block 2 and after attempt 1). The containers `n8n`, `n8n-rehearsal`, the volumes `n8n_data`, `n8n_rehearsal` and the database containers and volumes were only listed by name; no prune, pull, build or network command.

### n8n (the rehearsal instance)

| time (UTC) | write |
|---|---|
| 14:19:59 | block 3: owner account set up (`POST /rest/owner/setup`; a fake `example.com` address); 1 API key for the scripts (`POST /rest/api-keys`, 16 scopes), written into the local settings file, not printed |
| 14:20:05 | POST /data-tables name=demo_inbox (8 columns) |
| 14:20:05 | POST /data-tables name=demo_expected (9 columns) |
| 14:20:05 | POST /data-tables/<demo_expected>/rows (20 rows from data/demo_expected.csv) |
| 14:20:05 | POST /data-tables name=demo_orders (11 columns) |
| 14:20:05 | POST /data-tables/<demo_orders>/rows (30 rows from data/demo_orders.csv) |
| 14:20:05 | POST /data-tables name=demo_faq (4 columns) |
| 14:20:05 | POST /data-tables/<demo_faq>/rows (12 rows from data/demo_faq.csv) |
| 14:20:05 | POST /data-tables name=demo_drafts (11 columns) |
| 14:20:05 | POST /data-tables name=demo_run_log (15 columns) |
| 14:20:05 | POST /data-tables name=demo_test_results (15 columns) |
| 14:20:05 | POST /credentials name='Fake Anthropic (pairing test)' type=anthropicApi (fake key, Base URL = fake model in the container) |
| 14:20:13 | POST /rest/workflows name='01 Triage & Draft [pairing test: after fix]' from 01_after_test_copy.json (not published, active false) |
| 14:20:18 | A: DELETE rows/clear demo_drafts (0 rows deleted) |
| 14:20:19 | A: DELETE rows/clear demo_run_log (0 rows deleted) |
| 14:20:19 | A: DELETE rows/clear demo_inbox (0 rows deleted) |
| 14:20:19 | A: POST rows demo_inbox (4 rows from A.json) |
| 14:20:19 | A: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 14:20:20 | A: execution finished with status success |
| 14:20:26 | B: DELETE rows/clear demo_drafts (4 rows deleted) |
| 14:20:26 | B: DELETE rows/clear demo_run_log (4 rows deleted) |
| 14:20:26 | B: DELETE rows/clear demo_inbox (4 rows deleted) |
| 14:20:26 | B: POST rows demo_inbox (4 rows from B.json) |
| 14:20:26 | B: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 14:20:27 | B: execution finished with status success |
| 14:20:27 | C: DELETE rows/clear demo_drafts (4 rows deleted) |
| 14:20:27 | C: DELETE rows/clear demo_run_log (4 rows deleted) |
| 14:20:27 | C: DELETE rows/clear demo_inbox (4 rows deleted) |
| 14:20:27 | C: POST rows demo_inbox (4 rows from C.json) |
| 14:20:28 | C: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 14:20:29 | C: execution finished with status success |
| 14:20:29 | D: DELETE rows/clear demo_drafts (4 rows deleted) |
| 14:20:29 | D: DELETE rows/clear demo_run_log (4 rows deleted) |
| 14:20:29 | D: DELETE rows/clear demo_inbox (4 rows deleted) |
| 14:20:29 | D: POST rows demo_inbox (4 rows from D.json) |
| 14:20:29 | D: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 14:20:30 | D: execution finished with status success |
| 14:20:36 | POST /rest/workflows name='01 Triage & Draft [pairing test: before fix, 3f8fbcb]' from 01_before_test_copy.json (not published, active false) |
| 14:20:37 | before20: DELETE rows/clear demo_drafts (4 rows deleted) |
| 14:20:37 | before20: DELETE rows/clear demo_run_log (4 rows deleted) |
| 14:20:37 | before20: DELETE rows/clear demo_inbox (4 rows deleted) |
| 14:20:37 | before20: POST rows demo_inbox (20 rows from inbox_20.json) |
| 14:20:37 | before20: POST /rest/workflows/<before>/run (manual execution from Run Triage) |
| 14:20:39 | before20: execution finished with status success |
| 14:20:39 | after20: DELETE rows/clear demo_drafts (20 rows deleted) |
| 14:20:39 | after20: DELETE rows/clear demo_run_log (20 rows deleted) |
| 14:20:39 | after20: DELETE rows/clear demo_inbox (20 rows deleted) |
| 14:20:39 | after20: POST rows demo_inbox (20 rows from inbox_20.json) |
| 14:20:39 | after20: POST /rest/workflows/<after>/run (manual execution from Run Triage) |
| 14:20:42 | after20: execution finished with status success |
| 14:21:29 | 1 read-only API key for the supervisor (`POST /rest/api-keys`, 8 read scopes; not a block of `RERUN.md`). Tried with it: listing executions HTTP 200; creating a table HTTP 403, so nothing was created |

Row deletions: only the rows of `demo_drafts`, `demo_run_log` and `demo_inbox`, before each execution; the numbers are in the lines above. 2 workflows were created (the test copies), none was published, activated, changed or deleted. 1 credential was created. Executions: 6, all manual (`runs.md`, last section, H1 to H6). The rehearsal instance was left running when rework 1 was delivered.
