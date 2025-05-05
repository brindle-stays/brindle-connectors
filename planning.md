# Two weeks, four people, thirty-two connectors

Stayline switches the old interface off on **Monday, 29 March, at midnight**. Today is Monday, 15 March, and
nothing is moved. Fill the board before you look at the solution.

## What you know (made up for this exercise)

| Fact | Number |
|---|---|
| People | Priya, Tom, June, Ben, and each has two hours a day for this work |
| One agent, one connector | 10 minutes, and 6 agents at once stay below the shared limit |
| A person reads one changed connector | 15 minutes, for all 32 |
| One merge with all checks | 5 minutes, one after another, because all of them change `register.py` |
| `ruth_keller` | its tests can't run until Tuesday, 23 March |
| Owners | want to know the day of their move two days before |
| Fridays after 12:00 | no merges, because the weekend brings the most guests |

## The empty board

| | Mon 15 | Tue 16 | Wed 17 | Thu 18 | Fri 19 | Mon 22 | Tue 23 | Wed 24 | Thu 25 | Fri 26 |
|---|---|---|---|---|---|---|---|---|---|---|
| Rules and split | | | | | | | | | | |
| Agents write | | | | | | | | | | |
| People read | | | | | | | | | | |
| Merge | | | | | | | | | | |
| What if? | | | | | | | | | | |

Answer these four first: What is the narrow place? What comes before the first agent? What can go wrong for all
at once? Which day do you keep empty?

---

## One good solution

| | Mon 15 | Tue 16 | Wed 17 | Thu 18 | Fri 19 | Mon 22 | Tue 23 | Wed 24 | Thu 25 | Fri 26 |
|---|---|---|---|---|---|---|---|---|---|---|
| Rules and split | company file, claims, letter to owners | reviewer watches old changes | | | | | | | | |
| Agents write | 1 by hand, as the example | 3, side by side | 10 | 10 | | 7 | `ruth_keller` | | | |
| People read | the example, all four | 3 | 10 | 10 | | 7 | 1 | | | |
| Merge | 1 | | 3 | 10 | 10, before 12:00 | | 7 | 1 | | |
| What if? | | go back: one commit each | | | read the numbers of the week | | | `--switched-off` for all 32 | empty | empty |

**The reasons**

1. **Reading is the narrow place, not writing.** Six agents write 32 connectors in an hour. Reading takes
   32 x 15 minutes = 8 hours, and four people have 8 hours a day together. So 10 a day is the pace, with room for
   everything that comes back. More agents would only make the pile higher.
2. **The rules come first.** What a company file, a claim or a split doesn't say on Monday, six agents do wrong
   on Tuesday, at the same time.
3. **One, then three, then ten.** One by hand gives the example. Three show whether the split holds.
4. **Each merge is one connector and one commit,** so one bad connector goes back alone. The merges run one after
   another, and each one is checked together with everything that landed before it.
5. **`ruth_keller` waits for its tests.** A check that skips them is green and proves nothing.
6. **Wednesday is the rehearsal of the real day:** all 32 with the old interface switched off.
7. **Two days stay empty.** They are for what nobody knows yet, and they are the first thing that a plan in
   trouble gives away.

**Other good plans** put 8 or 12 on a day, or begin with the owners who have the fewest bookings. **Weak plans** have
all 32 written on Monday, the reading "in between", the first merge in week two, or no day for the rehearsal.
