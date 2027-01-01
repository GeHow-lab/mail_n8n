# Re-running the pairing test from scratch

This is how the pairing test of January 1, 2027 was run, step by step, so that it can be run again, for example after a change to `01 Triage & Draft` (`docs/contract.md` section 11 requires scenario A, step 6). It uses a temporary, self-hosted n8n in Docker, a local fake model and fake data only; no real model is called and nothing is sent.

Requirements: Docker with the image `n8nio/n8n:3.6.5` already on the machine (the run below does not download images), Python 3.9 or later, `curl`, and this repository as the working directory. Every address, port, password and key comes from an environment variable or a command-line argument; none is written in the scripts.

## 1. Settings

Pick a free local port (check with `lsof -nP -iTCP:<port> -sTCP:LISTEN`; no output means free) and a password, then set:

```sh
export N8N_PORT=<free port>                      # host port, published on 127.0.0.1 only
export N8N_URL=http://127.0.0.1:$N8N_PORT
export N8N_OWNER_EMAIL=<any address at example.com>
export N8N_OWNER_PASSWORD=<a password with upper case, lower case and a digit, at least 8 characters>
export N8N_CONTAINER=n8n-pairing-test
export FAKE_MODEL_PORT=<a port for the fake model inside the container, e.g. one above 8000>
export FAKE_API_KEY=<an obviously fake string, not shaped like a real key>
```

Keep these values out of the repository (the original run kept them in `.local/pairing_fix/`, which git ignores). The scripts also keep a login session and the instance's ids in `.local/pairing_fix/` (`PF_STATE` changes the file).

## 2. Start a temporary n8n

```sh
docker volume create --label purpose=pairing_fix n8n-pairing-test
docker run -d --pull=never --name n8n-pairing-test --label purpose=pairing_fix \
  -p 127.0.0.1:$N8N_PORT:5678 -v n8n-pairing-test:/home/node/.n8n \
  -e GENERIC_TIMEZONE=UTC -e TZ=UTC \
  -e N8N_DIAGNOSTICS_ENABLED=false -e N8N_DIAGNOSTICS_CONFIG_FRONTEND= -e N8N_DIAGNOSTICS_CONFIG_BACKEND= \
  -e N8N_VERSION_NOTIFICATIONS_ENABLED=false -e N8N_TEMPLATES_ENABLED=false \
  -e N8N_HIRING_BANNER_ENABLED=false -e N8N_PERSONALIZATION_ENABLED=false -e N8N_DYNAMIC_BANNERS_ENABLED=false \
  -e EXTERNAL_FRONTEND_HOOKS_URLS= -e N8N_COMMUNITY_PACKAGES_ENABLED=false -e N8N_AI_ENABLED=false \
  -e N8N_LICENSE_AUTO_RENEW_ENABLED=false -e N8N_SECURE_COOKIE=false \
  -e EXECUTIONS_DATA_SAVE_MANUAL_EXECUTIONS=true -e N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true \
  n8nio/n8n:3.6.5
sleep 15; docker logs n8n-pairing-test 2>&1 | grep 'Version:'     # expect: Version: 3.6.5
```

What each variable is for: `evidence/pairing_fix/env.md`. There is no `--restart`, so the container does not come back after a reboot.

## 3. Owner account and API key

```sh
curl -s -c /tmp/pf_cookies -X POST "$N8N_URL/rest/owner/setup" -H 'Content-Type: application/json' \
  -d "{\"email\":\"$N8N_OWNER_EMAIL\",\"firstName\":\"Pairing\",\"lastName\":\"Test\",\"password\":\"$N8N_OWNER_PASSWORD\"}" > /dev/null
curl -s -b /tmp/pf_cookies -X POST "$N8N_URL/rest/api-keys" -H 'Content-Type: application/json' \
  -d '{"label":"pairing-writer","expiresAt":null,"scopes":["workflow:create","workflow:read","workflow:list","credential:create","credential:list","credential:read","dataTable:create","dataTable:list","dataTable:read","dataTableColumn:read","dataTableRow:read","dataTableRow:create","dataTableRow:delete","execution:read","execution:list","project:list"]}' \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["data"]["rawApiKey"])'
export N8N_API_KEY=<the key printed above>
rm /tmp/pf_cookies
```

n8n allows at most 5 logins per minute per account. `pf_n8n.py` logs in once and then keeps the session.

## 4. Tables, credential, fake model

```sh
python3 evidence/pairing_fix/pf_n8n.py setup-tables      # the 7 tables of docs/contract.md; 30, 12 and 20 rows from data/
python3 evidence/pairing_fix/pf_n8n.py credential        # "Fake Anthropic (pairing test)": FAKE_API_KEY, Base URL = the fake model
python3 evidence/pairing_fix/make_inputs.py --check      # the answer tables and scenario files are as committed (exit 0)
python3 evidence/pairing_fix/pf_n8n.py fake-model-start  # copies fake_model.js and the 2 answer tables into the container and starts it
```

The fake model listens on 127.0.0.1 inside the container only, answers from `answers_4.json` and `answers_20.json`, returns an error for any other email, and logs every request to `/home/node/pairing/requests.jsonl` in the container.

## 5. Test copy and import

For the version in `workflows/` (after a change, this is the changed file):

```sh
python3 evidence/pairing_fix/make_test_copy.py --label after --file workflows/01_triage_and_draft.json \
  --out /tmp/01_after_test_copy.json --report /tmp/test_copy_check.md          # exit 0: only the allowed differences
python3 evidence/pairing_fix/pf_n8n.py import --label after --copy /tmp/01_after_test_copy.json --report /tmp/test_copy_check.md
```

The copy adds only the credential reference on `Claude Model` (by name) and a suffix to the workflow name. `import` saves it in n8n, reads it back and compares every node's name, type, version, parameters and position and all connections with the copy (exit 0: no difference). To test the version before the fix instead, use `--label before --git-rev 3f8fbcb`.

## 6. Run and judge

Scenario A (the rule of `docs/contract.md` section 11):

```sh
python3 evidence/pairing_fix/pf_n8n.py run --label PF2 --workflow after \
  --emails evidence/pairing_fix/scenarios/A.json --out /tmp/pf_results/PF2
python3 evidence/pairing_fix/compare.py scenario /tmp/pf_results/PF2; echo "exit $?"    # must be 0
```

`run` empties `demo_drafts`, `demo_run_log` and `demo_inbox`, adds the scenario's emails to `demo_inbox`, starts 1 manual execution from `Run Triage`, waits for it, and saves the 3 tables before and after, the fake model's requests and the runs per node. `compare.py` needs no n8n: it reads only these files.

The other checks of the original run:

```sh
for s in B C D; do
  python3 evidence/pairing_fix/pf_n8n.py run --label PF3$s --workflow after --emails evidence/pairing_fix/scenarios/$s.json --out /tmp/pf_results/PF3$s
  python3 evidence/pairing_fix/compare.py scenario /tmp/pf_results/PF3$s; echo "exit $?"       # must be 0
done
# the 20 demo emails, before and after (needs both imports of step 5)
python3 evidence/pairing_fix/pf_n8n.py run --label B20 --workflow before --emails evidence/pairing_fix/scenarios/inbox_20.json --out /tmp/pf_results/B20
python3 evidence/pairing_fix/pf_n8n.py run --label A20 --workflow after --emails evidence/pairing_fix/scenarios/inbox_20.json --out /tmp/pf_results/A20
python3 evidence/pairing_fix/compare.py pf4 /tmp/pf_results/B20 /tmp/pf_results/A20; echo "exit $?"   # must be 0
```

(In zsh a loop like the one above works as written; do not put 2 values into 1 variable and split it, zsh does not split it.) Run on the version before the fix, scenario A must exit 1 and print the mix-up (`results/R1/compare_output.txt`).

Self-test of the judging script, on the saved results of the original run: `python3 evidence/pairing_fix/make_bad_samples.py` (exit 0: the unbroken R2 passes and every broken sample fails).

## 7. Clean up

Check the names and labels first, then remove only these 2 objects:

```sh
docker inspect -f '{{.Name}} {{index .Config.Labels "purpose"}}' n8n-pairing-test      # /n8n-pairing-test pairing_fix
docker volume inspect -f '{{.Name}} {{index .Labels "purpose"}}' n8n-pairing-test      # n8n-pairing-test pairing_fix
docker stop n8n-pairing-test && docker rm n8n-pairing-test && docker volume rm n8n-pairing-test
```

Deleting the volume deletes the temporary n8n with its executions; save what you need first. After the original run, the container and the volume were left running for the supervisor to read, and are removed by the supervisor.
