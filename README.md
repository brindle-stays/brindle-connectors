# Brindle connectors

Thirty-two small programs that talk to the booking systems of the owners of Brindle Stays. Brindle Stays, its owners, its
people and the supplier Stayline are made up. Stayline is a stand-in in `stayline/`: nothing here calls a real booking system.

You need Python 3.11 or newer (no packages), git, and [Claude Code](https://code.claude.com/docs) with a plan or an API key.
On Windows use PowerShell, and write `python` where you read `python3`.

```
python check.py                  all connectors today
python check.py --switched-off   the same after 29 March
```

| Lesson | Folder | Begin with |
|---|---|---|
| 11-01 One setup for all | `company/` | `python company/prove.py`, then `sudo python3 company/install.py`, then prove again. **At the end: `--remove`** |
| 11-02 Split the work | `split/` | `python split/compare.py`, `python split/choose.py --claims` |
| 11-03 Worktrees and merges | `worktrees/` | `python worktrees/merge_queue.py` |
| 11-04 The reviewer | `reviewer/` | `python reviewer/score.py --which`, `python reviewer/review.py --ask 04` |
| 11-05 The bar | `catalog/` | `python catalog/measure_skill.py owner-letter --saved` |
| 11-06 The night | `night/` | `git switch night-start`, `python night/start.py`, `python night/morning.py` |
| 11-07 The first responder | `responder/` | `git switch break-ours`, `python responder/look.py --saved ours`, `python responder/card.py` |
| 11-08 The plan | `planning.md` | the empty board |

What asks real Claude says so at the top of its file, with the price. Everything else is free, and saved runs show the
results without a key. `python checks/test_fleet.py` tests the parts themselves.

Branches: `move-...` is finished work that waits, `rule-no-datetime` is a stricter check, `night-start` is the evening
before the night, `break-ours` and `break-supplier` are two broken builds.
`git switch main` and `git restore .` bring you back.
