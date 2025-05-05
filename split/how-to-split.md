# How to split a large job, and who holds the plan

**A part is good when** it has its own files, its own test, and is finished without waiting for another part.

| Cut | Parts | What happens (six connectors, three real runs each) |
|---|---|---|
| By step: bookings, nights, holds and prices, the rest | 4 | everybody changes all six files: none is finished |
| By connector | 6 | five of six land at once, one waits for a conflict in `register.py` |

**The split of the 32:** one connector is one part: `connectors/NAME.py` and its line in `register.py`. The test
`tests/test_NAME.py` belongs to nobody, and no agent changes it. `register.py` is the one shared file, so the merges come one after another.

**When more agents don't help:** when all of them wait for the same thing. The limit of the account, one database, one
person who reads.

| The plan is held by | Good when | Watch out |
|---|---|---|
| You: a few sessions beside each other | few parts, and you want to steer | you are the one who forgets |
| A lead agent with helpers | the parts aren't known before | it may cut differently every time, and it costs the lead's tokens too |
| A script | many equal parts, run again tomorrow | it does what is written, also when that is wrong |

**Who works on what** is written down: `python split/claims.py take NAME --who YOU`. The note runs out after half an
hour, so an agent that has crashed blocks nobody.
