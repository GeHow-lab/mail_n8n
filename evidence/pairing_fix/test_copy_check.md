### Test copy: before

- source: `git show 3f8fbcb:workflows/01_triage_and_draft.json`, 45418 bytes, sha256 `0ced0bfb91a7b12fdfc164f99ad10b376198ca396d3edbc3c7eb0c9334d03b3f`
- copy: `evidence/pairing_fix/test_copies/01_before_test_copy.json`, sha256 `2297304575b0a7d17fe5a669f4f9af505da7187e1dde333950658db2c03fe1fe`
- differences between source and copy, key by key (2):
  - `$.name: value changed`
  - `$.nodes[Claude Model].credentials: added`
- differences other than the allowed ones (workflow name; credentials of `Claude Model`): 0

### Read back from n8n: before

- nodes in the test copy: 26; nodes read back: 26
- compared for every node: name, type, typeVersion, parameters, position; and the whole connections object
- `Claude Model` credential read back: type `anthropicApi`, name 'Fake Anthropic (pairing test)'; it resolved to the credential made by the `credential` command: yes (ids compared, not written here)
- problems: 0
- read at 2027-01-01T12:50:02Z; active: False

### Note: the "before" workflow in n8n was created from an earlier form of this copy

The workflow labelled `before` in the temporary n8n (the one R1 and R6 ran on) was created at 12:46:05 UTC from an earlier output of `make_test_copy.py` (sha256 `6104f42e21462be5f6768a3b22301d4e2bd5e51bd590e28f5a733145462214a1`, kept outside the repository). It differed from the copy above in 1 line only: its credential reference was `{"id": null, "name": "Fake Anthropic (pairing test)"}`. `scripts/check_redlines.py` (R2) accepts only `{"name": ...}` in a credential reference, so the script was changed to write that form and the copy was written again; the check script was not changed. n8n stores the reference with the id of the credential it finds either way. The read-back above (12:50:02 UTC) compares the stored `before` workflow with the copy as it is now: no difference in any compared field, and the credential resolved to the fake credential.
### Test copy: after

- source: `workflows/01_triage_and_draft.json` (working tree), 45457 bytes, sha256 `221a4b6fc2e17d0c63ced9fcc51b010f20b1db9821f031b212c51ae2dfd25b5b`
- copy: `evidence/pairing_fix/test_copies/01_after_test_copy.json`, sha256 `9296b035663196f90d16e1660236ae05cb3f98c05d37223a7c96ae7f6e65fe97`
- differences between source and copy, key by key (2):
  - `$.name: value changed`
  - `$.nodes[Claude Model].credentials: added`
- differences other than the allowed ones (workflow name; credentials of `Claude Model`): 0

### Read back from n8n: after

- nodes in the test copy: 26; nodes read back: 26
- compared for every node: name, type, typeVersion, parameters, position; and the whole connections object
- `Claude Model` credential read back: type `anthropicApi`, name 'Fake Anthropic (pairing test)'; it resolved to the credential made by the `credential` command: yes (ids compared, not written here)
- problems: 0
- read at 2027-01-01T12:52:00Z; active: False

