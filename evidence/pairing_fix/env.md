# Environment of the pairing_fix test

Set up on 2027-01-01 between 12:37 and 12:46 UTC by the executor. The writes, in order, are in `writes.md`. This first instance ran debug1 and R1 to R7. It was deleted on 2027-01-01 at 14:18:39 UTC, as the first step of the rehearsal of `RERUN.md` in rework 1, and a new instance with the same names was set up from scratch with the blocks of `RERUN.md`: all sections down to "Rehearsal instance" describe the first instance; the last section says what is the same and what differs in the new one.

## Container, volume, port

| | value |
|---|---|
| image | `n8nio/n8n:3.6.5`, already on the machine (`docker images` listed it before the test); `docker run --pull=never`, so nothing was downloaded |
| volume | `n8n-pairing-test`, new, label `purpose=pairing_fix`, mounted at `/home/node/.n8n` |
| container | `n8n-pairing-test`, new, label `purpose=pairing_fix`, no `--restart` |
| port | the container's 5678 published on `127.0.0.1` only, on a port that `lsof -nP -iTCP:<port> -sTCP:LISTEN` showed free (5678 and 5679 were in use by the other 2 containers). The number is in `.local/pairing_fix/` with the other instance details, not here |
| network | docker's default bridge; no network was created |

The containers `n8n` and `n8n-rehearsal` and the volumes `n8n_data` and `n8n_rehearsal` were not stopped, changed or entered, and their ports were not called (only `docker ps -a` and `docker volume ls` listed them). No other container or volume was touched.

## Environment variables of the container

All of them are on the `docker run` command line; none holds a secret.

| variable | value | why |
|---|---|---|
| `GENERIC_TIMEZONE`, `TZ` | `UTC` | times in UTC |
| `N8N_DIAGNOSTICS_ENABLED` | `false` | no telemetry |
| `N8N_DIAGNOSTICS_CONFIG_FRONTEND`, `N8N_DIAGNOSTICS_CONFIG_BACKEND` | empty | no telemetry endpoints |
| `N8N_VERSION_NOTIFICATIONS_ENABLED` | `false` | no version check |
| `N8N_TEMPLATES_ENABLED` | `false` | no template requests |
| `N8N_HIRING_BANNER_ENABLED`, `N8N_PERSONALIZATION_ENABLED`, `N8N_DYNAMIC_BANNERS_ENABLED` | `false` | no banners or survey |
| `EXTERNAL_FRONTEND_HOOKS_URLS` | empty | no external hooks |
| `N8N_COMMUNITY_PACKAGES_ENABLED` | `false` | no community nodes |
| `N8N_AI_ENABLED` | `false` | n8n's built-in AI features off |
| `N8N_LICENSE_AUTO_RENEW_ENABLED` | `false` | no licence renewal (the log says "Automatic license renewal is disabled") |
| `N8N_SECURE_COOKIE` | `false` | the scripts log in over plain HTTP on 127.0.0.1 |
| `EXECUTIONS_DATA_SAVE_MANUAL_EXECUTIONS` | `true` | manual executions are kept, so they can be read back |
| `N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS` | `true` | settings file readable by its owner only |

Each variable name was looked up in n8n's own configuration code inside this container (`@n8n/config/dist/configs/*.js`; `N8N_COMMUNITY_PACKAGES_ENABLED` in `dist/modules/community-packages/community-packages.config.js`) after the container started: all exist in 3.6.5. This lowers outgoing requests; it does not prove that the container made none (no traffic was captured). n8n's SSRF protection is off by default in 3.6.5 (`N8N_SSRF_PROTECTION_ENABLED`, default `false` in `ssrf-protection.config.js`), which is what lets the model node reach the fake model on 127.0.0.1.

## n8n version

- `docker logs n8n-pairing-test` printed `Version: 3.6.5` and `Cluster aligned on version 3.6.5` at start.
- `docker exec n8n-pairing-test n8n --version` printed `3.6.5`.
- The image tag is `3.6.5`.

## Fake model

- `fake_model.js`, Node standard library only, run inside the same container with the container's Node (v26.14.0): `docker exec -d n8n-pairing-test node /home/node/pairing/fake_model.js --host 127.0.0.1 --port <FAKE_MODEL_PORT> --answers answers_4.json,answers_20.json --log requests.jsonl`. It listens on 127.0.0.1 inside the container only; no port of it is published. It makes no outbound request.
- Credential: 1 Anthropic credential `Fake Anthropic (pairing test)` made with the public API: API key = an obviously fake string (from `FAKE_API_KEY`, not shaped like a real key), Base URL = `http://127.0.0.1:<FAKE_MODEL_PORT>`, no custom header. n8n's Anthropic node sends its requests to `<Base URL>/v1/messages` (`LmChatAnthropic.node.js` in the container: `baseURL = credentials.url`). The node's model stays `claude-haiku-5-5`; the fake model logs the model id it receives (`requests.jsonl`, field `model`).
- How n8n's agent (node version 3.1) talks to it, read in the container's source (`ToolsAgent/V3/helpers/runAgent.js`, `ToolsAgent/common.js`): with an output parser the agent offers the model a tool `format_final_json_response` and tells it to give its final answer through that tool; a tool call to any other tool comes back to n8n as an engine request, n8n runs that tool node, and calls the model again with the result. The fake model answers in that way (`fake_model.js` header). Seen in R1 to R7: `lookup_order` and `search_faq` each have runs of their own in the execution record (`runs.md`, "runs per node"), and the request log shows the rows they returned (`tool_results_received`). The debug execution debug1 (Z-3 alone) ran `lookup_order` only; `search_faq` ran 0 times in it.
- The request bodies were not streamed (`"stream": false` on every line of every `requests.jsonl`).

## Tables, workflows, executions

- Tables: the 7 tables of `docs/contract.md` sections 4 and 6 were created with n8n's public API (`POST /api/v1/data-tables`, columns and types from the contract: `total_usd` and `duration_ms` numbers, the 5 `_pass` columns booleans, every other column a string), by `pf_n8n.py setup-tables`. The rows of `demo_orders` (30), `demo_faq` (12) and `demo_expected` (20) were added from `data/*.csv`; read back, they equal the CSV files cell by cell and in order (checked on 2027-01-01 at about 12:46 UTC with `pf_n8n.py`'s `csv_rows` and `rows`). `demo_inbox` is filled before each execution from the scenario file. The README's Import steps (Import CSV in the editor) were not used.
- Workflows: the 2 test copies were saved with n8n's internal REST API (`POST /rest/workflows`, logged in as the owner), which is the endpoint that saves a workflow; the editor and "Import from File" were not used. n8n filled in the credential id when saving (found by type and name; `test_copy_check.md`).
- Executions: n8n's internal REST API for a manual run (`POST /rest/workflows/<id>/run` with `{"triggerToStartFrom": {"name": "Run Triage"}}`, handled by `runManually` in the workflows controller; it runs the version saved in n8n). Every execution is recorded with mode `manual` (`run.json`). The public API's run endpoint was not usable: it needs a licence feature (`PUBLIC_API_WORKFLOW_RUN`).
- Reading back: workflows, executions and table rows with the public API and the scripts' API key (`pf_n8n.py`). The raw execution records are in `.local/pairing_fix/executions/` (not in the repository); the supervisor's read-only way is in `.local/pairing_fix/supervisor_read.md`.
- n8n limits logins to 5 per minute per account (`controllers/auth.controller.js`, `keyedRateLimit`); one attempt at R7 hit that limit before it started an execution (`runs.md` #8). Since then the scripts keep 1 login session in `.local/pairing_fix/`.
- Notes in the start log that did not affect the test: Python is missing in the image (the Python task runner does not start; all Code nodes of `01` are JavaScript), and the internal task runner mode is marked as deprecated.

## Rehearsal instance (rework 1)

Set up on 2027-01-01 between 14:19:46 and 14:20:13 UTC by the blocks of `RERUN.md` sections 1 to 5, run as they stood then (`results/rehearsal/blocks.md`; the end of block 2 was changed afterwards, see `RERUN.md`, Rehearsal); the writes are in `writes.md`, section "Rework 1". It ran the 6 rehearsal executions H1 to H6 (`runs.md`, last section), which are not counted for PF-1 to PF-4. It was left running when rework 1 was delivered, as `brief_rework1.md` section 3.2 asks; removing it is left to the supervisor (`brief.md` section 4, point 5).

- The same as the first instance: image `n8nio/n8n:3.6.5` with `--pull=never`; container and volume `n8n-pairing-test` with label `purpose=pairing_fix`, no `--restart`, the volume at `/home/node/.n8n`; the same 17 environment variables (the `docker run` of `RERUN.md` section 2); the port published on `127.0.0.1` only; docker's default bridge; the 7 tables made by `pf_n8n.py setup-tables` from the same CSV files; 1 credential `Fake Anthropic (pairing test)` with a fake key; the fake model inside the container on 127.0.0.1, not published; the 2 test copies byte for byte the ones in `test_copies/` (same sha256, `results/rehearsal/blocks.md`).
- Different: another free port on 127.0.0.1 and another port for the fake model inside the container (both only in `.local/pairing_fix/rerun-2/`); another owner account (a fake `example.com` address) and new API keys; the scripts' state file is `.local/pairing_fix/rerun-2/state.json`, not `.local/pairing_fix/state.json`.
- n8n version: in the rehearsal, block 2 printed `Version: 3.6.5` from the start log (`results/rehearsal/blocks.md`, 14:19:46); the executor did not run `n8n --version` in this container and did not look up the environment variable names again in its code (same image as the first instance). Afterwards the supervisor ran `docker exec n8n-pairing-test n8n --version` in it during the spot check; it printed 3.6.5 (`supervisor_check.md` section 10.4).
- Not done on this instance by the executor: the cell-by-cell check of `demo_orders`, `demo_faq` and `demo_expected` against the CSV files (line 54 above is about the first instance; here block 4 printed the numbers of rows added, 20, 30 and 12). Each execution does count the rows of `demo_orders` (30), `demo_faq` (12) and `demo_expected` (20) before it starts (`pf_n8n.py run`). `compare.py` ended with exit code 0 for rehearsal A, B, C and D, each against its own scenario, and for before20 against after20, as it did for R2 to R5 and for R6 against R7 (the `compare_output.txt` in `results/rehearsal/A/`, `B/`, `C/`, `D/` and `PF4/`). The supervisor's spot check counted the rows of these 3 tables on this instance (30, 12 and 20) and did not compare them cell by cell (`supervisor_check.md` section 10.4).
