# Items per node run, from the raw execution records

Written by `evidence/pairing_fix/node_items.py` from the execution records kept in `.local/pairing_fix/executions/` (not in the repo). Executions are named as in `evidence/pairing_fix/runs.md`.

## 1. Items per run of each loop node

Each cell: number of runs; then the item counts on the main outputs, as `[output 0, output 1, ...]` with how many runs had that shape. `Next Email` output 0 is "done", output 1 is "loop"; `Pre-check OK?` output 0 is "true", output 1 is "false". "not run" means the node has no run in that execution.

| node | debug1 | R1 | R6 | R2 | R3 | R4 | R5 | R7 |
|---|---|---|---|---|---|---|---|---|
| Next Email | 2 runs: [0, 1] x1, [1, 0] x1 | 5 runs: [0, 1] x4, [4, 0] x1 | 21 runs: [0, 1] x20, [20, 0] x1 | 5 runs: [0, 1] x4, [4, 0] x1 | 5 runs: [0, 1] x4, [4, 0] x1 | 5 runs: [0, 1] x4, [4, 0] x1 | 5 runs: [0, 1] x4, [4, 0] x1 | 21 runs: [0, 1] x20, [20, 0] x1 |
| Pre-check | 1 runs: [1] x1 | 4 runs: [1] x4 | 20 runs: [1] x20 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 20 runs: [1] x20 |
| Pre-check OK? | 1 runs: [1, 0] x1 | 4 runs: [0, 1] x1, [1, 0] x3 | 20 runs: [1, 0] x20 | 4 runs: [0, 1] x1, [1, 0] x3 | 4 runs: [1, 0] x3, [0, 1] x1 | 4 runs: [1, 0] x3, [0, 1] x1 | 4 runs: [0, 1] x1, [1, 0] x3 | 20 runs: [1, 0] x20 |
| Pre-check Result | not run | 1 runs: [1] x1 | not run | 1 runs: [1] x1 | 1 runs: [1] x1 | 1 runs: [1] x1 | 1 runs: [1] x1 | not run |
| Triage Agent | 1 runs: [1, 0] x1 | 3 runs: [1, 0] x3 | 20 runs: [1, 0] x20 | 3 runs: [1, 0] x3 | 3 runs: [1, 0] x3 | 3 runs: [1, 0] x3 | 3 runs: [1, 0] x3 | 20 runs: [1, 0] x20 |
| Agent Result | 1 runs: [1] x1 | 3 runs: [1] x3 | 20 runs: [1] x20 | 3 runs: [1] x3 | 3 runs: [1] x3 | 3 runs: [1] x3 | 3 runs: [1] x3 | 20 runs: [1] x20 |
| Agent Error Result | not run | not run | not run | not run | not run | not run | not run | not run |
| Triage Result | 1 runs: [1] x1 | 4 runs: [1] x4 | 20 runs: [1] x20 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 20 runs: [1] x20 |
| Write Draft | 1 runs: [1] x1 | 4 runs: [1] x4 | 20 runs: [1] x20 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 20 runs: [1] x20 |
| Write Log | 1 runs: [1] x1 | 4 runs: [1] x4 | 20 runs: [1] x20 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 20 runs: [1] x20 |
| Mark Processed | 1 runs: [1] x1 | 4 runs: [1] x4 | 20 runs: [1] x20 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 4 runs: [1] x4 | 20 runs: [1] x20 |

Largest number of items on one output in one run, over the nodes from `Pre-check` to `Mark Processed` (that is, all nodes above except `Next Email`), and over the "loop" output of `Next Email`:

- debug1: nodes `Pre-check` to `Mark Processed` 1; `Next Email` loop output 1
- R1: nodes `Pre-check` to `Mark Processed` 1; `Next Email` loop output 1
- R6: nodes `Pre-check` to `Mark Processed` 1; `Next Email` loop output 1
- R2: nodes `Pre-check` to `Mark Processed` 1; `Next Email` loop output 1
- R3: nodes `Pre-check` to `Mark Processed` 1; `Next Email` loop output 1
- R4: nodes `Pre-check` to `Mark Processed` 1; `Next Email` loop output 1
- R5: nodes `Pre-check` to `Mark Processed` 1; `Next Email` loop output 1
- R7: nodes `Pre-check` to `Mark Processed` 1; `Next Email` loop output 1

## 2. R1 round by round (before the fix, scenario A: Z-1 Z-2 Z-3 Z-4)

A round is one pass through the loop; round n is the n-th run of `Pre-check` (rounds are numbered from 1, runs from 0). `Triage Agent` and `Agent Result` run only in the rounds where `Pre-check OK?` sent the email to its true output, so their k-th run is placed in the k-th such round; the "reason of" column agrees with this placing (the fake model starts every reason with the id of the email it was asked about). The column also shows which run of `Pre-check OK?` the record gives as the source of that `Triage Agent` run. "reason of" names the email whose content the `reason` field carries; `Triage Result`, `Write Draft`, `Write Log` and `Mark Processed` run once in every round, in order.

| round | `Pre-check` email | `Pre-check OK?` | `Agent Result` run: email_id, reason of | `Triage Result`: email_id, reason of | `Write Log` row: email_id, reason of | `Mark Processed`: row updated |
|---|---|---|---|---|---|---|
| 1 | Z-1 | false | not run this round | Z-1, pre-check text | Z-1, pre-check text | Z-1 |
| 2 | Z-2 | true | run 0 (its Triage Agent run names Pre-check OK? run 0 as source): Z-2, Z-2 | Z-2, Z-2 | Z-2, Z-2 | Z-2 |
| 3 | Z-3 | true | run 1 (its Triage Agent run names Pre-check OK? run 1 as source): Z-2, Z-3 | Z-2, Z-3 | Z-2, Z-3 | no row (empty item) |
| 4 | Z-4 | true | run 2 (its Triage Agent run names Pre-check OK? run 2 as source): Z-3, Z-4 | Z-3, Z-4 | Z-3, Z-4 | Z-3 |

Runs of `Agent Error Result` in R1: 0.

