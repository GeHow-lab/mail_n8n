# Re-running the pairing test from scratch

This is how to run the pairing test of January 1, 2027 again on a new temporary n8n, for example after a change to `01 Triage & Draft`: `docs/contract.md` section 11 requires scenario A (step 6) to pass on the changed workflow before the change is merged. It uses a temporary, self-hosted n8n in Docker, a local fake model and fake data only; no real model is called and nothing is sent.

Requirements: Docker with the image `n8nio/n8n:3.6.5` already on the machine (the steps below do not download images), `zsh`, Python 3.9 or later, `curl`, `lsof`, and this repository as the working directory. The host port, the owner account and its password, the fake model's port and the fake key are set in a local settings file (step 1), where step 3 also stores the API key; none of them is written in the scripts or in this file. Two values are fixed and written out: the loopback address `127.0.0.1` (in this file and in the scripts) and the container's own port 5678 (in the `docker run` command of step 2).

**How to run the blocks.** Each `sh` block below is a `zsh` script. Save a block to a file and run it with `zsh -e <file>` from the repository root; the block's exit code is the one to look at. Blocks 1 to 8 start by loading the settings file, so they can run in separate shells; block 9 (clean up) reads no settings. `evidence/pairing_fix/rerun_blocks.py` does this: `python3 evidence/pairing_fix/rerun_blocks.py check` passes each block to `zsh -n` (syntax only), and `python3 evidence/pairing_fix/rerun_blocks.py run <number> --log <file>` runs block `<number>` with `zsh -e`.

## 1. Settings

Make a new folder under `.local/` for this instance (git ignores `.local/`), for example `.local/pairing_fix/rerun-2/`, and in it a file `settings.env` with these 8 lines, filled in:

```text
N8N_PORT=a free port on this machine (check it with: lsof -nP -iTCP:PORT -sTCP:LISTEN; no output means free)
N8N_URL="http://127.0.0.1:$N8N_PORT"
N8N_OWNER_EMAIL=any address at example.com
N8N_OWNER_PASSWORD=a password with upper case, lower case and a digit, at least 8 characters
FAKE_MODEL_PORT=a port for the fake model inside the container, for example one above 8000
FAKE_API_KEY=an obviously fake string, not shaped like a real key
PF_STATE=.local/pairing_fix/rerun-2/state.json
PF_OUT=a folder for the saved results, for example .local/pairing_fix/rerun-2/results
```

`PF_STATE` must be a new file in the new folder, one for each new instance. The scripts keep in that folder the instance's ids (workflows, credential, executions), a login session, a log of their operations and the raw execution records. An older state file, for example the one of the January 1, 2027 run in `.local/pairing_fix/state.json`, may stay where it is, but must not be used for a new instance: its ids belong to the old instance, `pf_n8n.py import` stops when the workflow label is already in it, and `pf_n8n.py run` would start a workflow id the new instance does not have. Step 3 adds the line `N8N_API_KEY=...` to `settings.env` itself, so keep that file to yourself.

Then, in the terminal, point `PF_SETTINGS` at the file, for example `export PF_SETTINGS=.local/pairing_fix/rerun-2/settings.env`, and run block 1. It checks the settings and prints `settings OK`.

```sh
set -a; . "${PF_SETTINGS:?set PF_SETTINGS to the path of your settings.env first}"; set +a
chmod 600 "$PF_SETTINGS"
: "${N8N_PORT:?}" "${N8N_URL:?}" "${N8N_OWNER_EMAIL:?}" "${N8N_OWNER_PASSWORD:?}" "${FAKE_MODEL_PORT:?}" "${FAKE_API_KEY:?}" "${PF_STATE:?}" "${PF_OUT:?}"
if [[ -e $PF_STATE ]]; then echo "PF_STATE already exists: use a new file for a new instance" >&2; false
elif lsof -nP -iTCP:"$N8N_PORT" -sTCP:LISTEN >/dev/null; then echo "port $N8N_PORT is in use: pick another" >&2; false
else echo "settings OK"; fi
```

If `PF_STATE` already exists or the port is in use, it says so and ends with exit code 1 (the rehearsal below tried the first case, not the second).

## 2. Start a temporary n8n

```sh
set -a; . "${PF_SETTINGS:?set PF_SETTINGS to the path of your settings.env first}"; set +a
docker volume create --label purpose=pairing_fix n8n-pairing-test
docker run -d --pull=never --name n8n-pairing-test --label purpose=pairing_fix \
  -p "127.0.0.1:$N8N_PORT:5678" -v n8n-pairing-test:/home/node/.n8n \
  -e GENERIC_TIMEZONE=UTC -e TZ=UTC \
  -e N8N_DIAGNOSTICS_ENABLED=false -e N8N_DIAGNOSTICS_CONFIG_FRONTEND= -e N8N_DIAGNOSTICS_CONFIG_BACKEND= \
  -e N8N_VERSION_NOTIFICATIONS_ENABLED=false -e N8N_TEMPLATES_ENABLED=false \
  -e N8N_HIRING_BANNER_ENABLED=false -e N8N_PERSONALIZATION_ENABLED=false -e N8N_DYNAMIC_BANNERS_ENABLED=false \
  -e EXTERNAL_FRONTEND_HOOKS_URLS= -e N8N_COMMUNITY_PACKAGES_ENABLED=false -e N8N_AI_ENABLED=false \
  -e N8N_LICENSE_AUTO_RENEW_ENABLED=false -e N8N_SECURE_COOKIE=false \
  -e EXECUTIONS_DATA_SAVE_MANUAL_EXECUTIONS=true -e N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true \
  n8nio/n8n:3.6.5
ready=0
for i in {1..180}; do
  if docker logs n8n-pairing-test 2>&1 | grep -q 'Editor is now accessible' && curl -fs "$N8N_URL/healthz" >/dev/null; then
    ready=1; break
  fi
  sleep 1
done
if [[ $ready != 1 ]]; then
  echo "n8n did not become ready: after 180 tries the start log has no 'Editor is now accessible' line or /healthz does not answer" >&2
  exit 1
fi
docker logs n8n-pairing-test 2>&1 | grep 'Version: 3.6.5'
```

The last line must print `Version: 3.6.5`. The loop tries up to 180 times, with a 1-second pause after each try that fails, until the start log has the line `Editor is now accessible` and `/healthz` answers; if the 180 tries run out first, the block prints a message on the error output and ends with exit code 1. The loop waits for the log line as well because, in the rehearsal, `/healthz` already answered while the database was still being set up, before n8n printed its version (`results/rehearsal/blocks.md`). What each variable is for: `evidence/pairing_fix/env.md`. There is no `--restart`, so the container does not come back after a reboot. The port is published on `127.0.0.1` only.

## 3. Owner account and API key

```sh
set -a; . "${PF_SETTINGS:?set PF_SETTINGS to the path of your settings.env first}"; set +a
cookies="$(dirname "$PF_STATE")/setup_cookies.txt"
mkdir -p "$(dirname "$PF_STATE")"
curl -fs -c "$cookies" -X POST "$N8N_URL/rest/owner/setup" -H 'Content-Type: application/json' \
  -d "{\"email\":\"$N8N_OWNER_EMAIL\",\"firstName\":\"Pairing\",\"lastName\":\"Test\",\"password\":\"$N8N_OWNER_PASSWORD\"}" > /dev/null
key=$(curl -fs -b "$cookies" -X POST "$N8N_URL/rest/api-keys" -H 'Content-Type: application/json' \
  -d '{"label":"pairing-writer","expiresAt":null,"scopes":["workflow:create","workflow:read","workflow:list","credential:create","credential:list","credential:read","dataTable:create","dataTable:list","dataTable:read","dataTableColumn:read","dataTableRow:read","dataTableRow:create","dataTableRow:delete","execution:read","execution:list","project:list"]}' \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["data"]["rawApiKey"])')
[[ -n $key ]]
printf 'N8N_API_KEY=%s\n' "$key" >> "$PF_SETTINGS"
echo "API key added to the settings file"
```

The key is not printed; it goes into `settings.env`. The login cookie of this step stays in the state folder. n8n allows at most 5 logins per minute per account; `pf_n8n.py` logs in once and then keeps its session in the state folder.

## 4. Tables, credential, fake model

```sh
set -a; . "${PF_SETTINGS:?set PF_SETTINGS to the path of your settings.env first}"; set +a
python3 evidence/pairing_fix/pf_n8n.py setup-tables      # the 7 tables of docs/contract.md; 30, 12 and 20 rows from data/
python3 evidence/pairing_fix/pf_n8n.py credential        # "Fake Anthropic (pairing test)": FAKE_API_KEY, Base URL = the fake model
python3 evidence/pairing_fix/make_inputs.py --check      # the answer tables and scenario files are as committed
python3 evidence/pairing_fix/pf_n8n.py fake-model-start  # copies fake_model.js and the 2 answer tables into the container and starts it
```

The fake model listens on 127.0.0.1 inside the container only, answers from `answers_4.json` and `answers_20.json`, returns an error for any other email, and logs every request to `/home/node/pairing/requests.jsonl` in the container.

## 5. Test copy and import

For the version in `workflows/` (after a change, this is the changed file):

```sh
set -a; . "${PF_SETTINGS:?set PF_SETTINGS to the path of your settings.env first}"; set +a
mkdir -p "$PF_OUT"
python3 evidence/pairing_fix/make_test_copy.py --label after --file workflows/01_triage_and_draft.json \
  --out "$PF_OUT/01_after_test_copy.json" --report "$PF_OUT/test_copy_check.md"
python3 evidence/pairing_fix/pf_n8n.py import --label after --copy "$PF_OUT/01_after_test_copy.json" --report "$PF_OUT/test_copy_check.md"
```

The copy adds only the credential reference on `Claude Model` (by name) and a suffix to the workflow name (`make_test_copy.py` exits 1 if anything else differs). `import` saves it in n8n, reads it back and compares every node's name, type, version, parameters and position and all connections with the copy (exit 0: no difference).

## 6. Run and judge

Scenario A, the merge rule of `docs/contract.md` section 11:

```sh
set -a; . "${PF_SETTINGS:?set PF_SETTINGS to the path of your settings.env first}"; set +a
python3 evidence/pairing_fix/pf_n8n.py run --label A --workflow after \
  --emails evidence/pairing_fix/scenarios/A.json --out "$PF_OUT/A"
python3 evidence/pairing_fix/compare.py scenario "$PF_OUT/A" --scenario evidence/pairing_fix/scenarios/A.json
```

The block must end with exit code 0 (`compare.py` prints `result: PASS`). `run` empties `demo_drafts`, `demo_run_log` and `demo_inbox`, adds the scenario's emails to `demo_inbox`, starts 1 manual execution from `Run Triage`, waits for it, and saves the 3 tables before and after, the fake model's requests, and from the execution record its status, the run id `Start Run` put out, the email each run of `Pre-check` received and the runs per node. `compare.py` needs no n8n: here it reads these saved files and files of this repository (the scenario file, the answer table `answers_4.json`, `data/demo_orders.csv`, `data/demo_faq.csv` and `workflows/01_triage_and_draft.json`); what it checks is listed at the top of `compare.py`.

The other checks of the January 1, 2027 run. Scenarios B, C and D on the same version:

```sh
set -a; . "${PF_SETTINGS:?set PF_SETTINGS to the path of your settings.env first}"; set +a
for s in B C D; do
  python3 evidence/pairing_fix/pf_n8n.py run --label "$s" --workflow after \
    --emails "evidence/pairing_fix/scenarios/$s.json" --out "$PF_OUT/$s"
  python3 evidence/pairing_fix/compare.py scenario "$PF_OUT/$s" --scenario "evidence/pairing_fix/scenarios/$s.json"
done
```

The 20 demo emails on the version before the fix and on the version in `workflows/`, compared row by row. This needs the version before the fix as a second test copy:

```sh
set -a; . "${PF_SETTINGS:?set PF_SETTINGS to the path of your settings.env first}"; set +a
python3 evidence/pairing_fix/make_test_copy.py --label before --git-rev 3f8fbcb \
  --out "$PF_OUT/01_before_test_copy.json" --report "$PF_OUT/test_copy_check.md"
python3 evidence/pairing_fix/pf_n8n.py import --label before --copy "$PF_OUT/01_before_test_copy.json" --report "$PF_OUT/test_copy_check.md"
python3 evidence/pairing_fix/pf_n8n.py run --label before20 --workflow before \
  --emails evidence/pairing_fix/scenarios/inbox_20.json --out "$PF_OUT/before20"
python3 evidence/pairing_fix/pf_n8n.py run --label after20 --workflow after \
  --emails evidence/pairing_fix/scenarios/inbox_20.json --out "$PF_OUT/after20"
python3 evidence/pairing_fix/compare.py pf4 "$PF_OUT/before20" "$PF_OUT/after20"
```

Both blocks must end with exit code 0. Scenario A run on the version before the fix exits 1 and shows the mix-up (`results/R1/compare_output.txt`; no block here runs it, and the rehearsal below did not).

Self-test of the judging script, on the saved results of the January 1, 2027 run (no n8n needed): `python3 evidence/pairing_fix/make_bad_samples.py` (exit 0: each of its cases ended with the exit code expected for it).

## 7. Clean up

This removes only the container and the volume named `n8n-pairing-test`, and only if both carry the label `purpose=pairing_fix`:

```sh
[[ "$(docker inspect -f '{{.Name}} {{index .Config.Labels "purpose"}}' n8n-pairing-test)" == '/n8n-pairing-test pairing_fix' ]] \
  && [[ "$(docker volume inspect -f '{{.Name}} {{index .Labels "purpose"}}' n8n-pairing-test)" == 'n8n-pairing-test pairing_fix' ]] \
  && docker stop n8n-pairing-test && docker rm n8n-pairing-test && docker volume rm n8n-pairing-test
```

Deleting the volume deletes the temporary n8n with its executions; save what you need first. The state folder of step 1 stays; it is not used again.

## Rehearsal (January 1, 2027)

The blocks above were run on January 1, 2027 between 14:18 and 14:22 UTC, with a new `PF_STATE` while the old state file `.local/pairing_fix/state.json` stayed in place. Blocks 1 and 3 to 9 ran as they stand now; block 2 ran in 2 earlier versions, which differ from the block above only in the lines after the `docker run` command. In order (`results/rehearsal/blocks.md`): block 9 deleted the instance of the earlier run (exit code 0); block 1 ended with exit code 0; block 2, in its first version, ended with exit code 1, because `/healthz` answered before n8n had finished setting up its database, so the version line was not in the log yet. Its wait loop was then changed to wait for `Editor is now accessible` as well, block 9 removed the half-started container and volume (exit code 0), and the rehearsal started again from block 1: from then on blocks 1 to 8 each ended with exit code 0. Scenario A passed (`compare.py ... --scenario evidence/pairing_fix/scenarios/A.json`, exit 0), and so did B, C, D and the 20 emails before and after. Afterwards block 1 was run once more and refused the existing state file (exit code 1, as step 1 says). Each step, exit code and output: `results/rehearsal/blocks.md`; the executions: `runs.md`, last section.

After the rehearsal, the end of block 2 was changed once more (review round 2): when the 180 tries run out, the block prints a message and ends with exit code 1, where before it went on to the version line. Block 2 as it stands now was not run on a container. It was checked with `python3 evidence/pairing_fix/rerun_blocks.py check` (`zsh -n`) and with `python3 evidence/pairing_fix/test_rerun_wait.py`, which runs the block with stand-ins for `docker`, `curl` and `sleep` (4 cases, `results/rerun_wait_test.txt`).

Not rehearsed as written: scenario A on the version before the fix (see step 6); block 1 refusing a port in use; block 9 at the end (the rehearsal instance was left running); block 2 as it stands now (see above).
