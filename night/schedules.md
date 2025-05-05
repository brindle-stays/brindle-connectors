# Work while nobody watches

| | Goal | On your computer | In the cloud |
|---|---|---|---|
| Command | `/goal CONDITION` | `/loop 1h PROMPT` | `/schedule`, or claude.ai/code/routines |
| Runs | until the condition is met, or the limit | every so often, at least 1 minute apart | at a time, at least 1 hour apart |
| Computer on? | yes | yes, and the session open | no |
| Sees | your folder | your folder | a fresh copy from GitHub |
| Ends | by itself | after 30 days, or `Esc` | when you switch it off |
| Needs | nothing more | nothing more | Pro, Max, Ultra, Team or Enterprise |

A third way is a scheduled task in the desktop app: your computer must be on, but no session has to be open.

**Nobody can say yes at night.** `--permission-prompts none` refuses what would need a person, and the run goes on
without it.

**Four things that hold a night together:** a condition that a command can prove, two limits (rounds and money), a
commit after each part, and a progress file for what the code doesn't say. In the morning: `python night/morning.py`.

**Steering a long session:** `/goal` shows the state, `/goal clear` ends it, `Esc` stops the step, `/rewind` goes back to
an earlier point (only for files that Claude's edit tools changed: everything else comes back with git), and
`claude --resume` opens an old session.
