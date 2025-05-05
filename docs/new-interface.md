# Stayline: from the old interface to the new one

The old interface (`stayline/old.py`) is switched off on **29 March 2027**.
After that day every call fails.

- Old calls: `old.ask(...)`
- New calls: `new.get(...)` and `new.post(...)`

**A booking**
- old: `BOOKING`, `REF` → one line of text
- new: `get("/bookings/BR-4471")` → `guest.name`, `home`, `nights` (every night),
  `total.dollars`, `cleaning_fee.dollars`

**Free nights**
- old: `FREE`, `HOME`, `MONTH` as MM/YYYY → all nights at once
- new: `get("/homes/<code>/free", month="2027-04", page=1)` → `nights`,
  **10 on a page**, and `next_page` (empty on the last one)

**Hold a night**
- old: `HOLD`, `HOME`, `DAY`, `MINUTES` → `OK H-1` or `NO`
- new: `post("/homes/<code>/holds", key=..., night=..., seconds=...)` → `held`, `id`

**Change a price**
- old: `PRICE`, `HOME`, `DAY`, `CENTS`
- new: `post("/homes/<code>/prices", key=..., night=..., dollars="180.00")`

**Report a damage**
- old: `DAMAGE`, `HOME`, `TEXT`, `URGENT` as Y or N → `OK D-1`
- new: `post("/homes/<code>/damages", key=..., text=..., urgent=True)` → `id`

**Cleaning**
- old: `CLEAN`, `HOME` → `N`, `C` or `K`
- new: `get("/homes/<code>/cleaning")` → `state`: `dirty`, `clean` or `checked`

**For all of them**
- Days are `2027-04-01` instead of `01/04/2027`. Money is text in dollars instead of cents.
- Every `post` needs a `key`. The same key twice changes nothing the second time, so it
  names what is asked: `f"hold {home} {night}"`.
- The codes of the homes stay the same.
