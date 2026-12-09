# Candidates — Friday 5 PM Hotfix commit line

Char counts include every character (no trailing newline in the file).

| # | Line | Chars |
|---|------|------:|
| 1 | `fix: Friday deploy broke login; reverted` | 40 |
| 2 | `hotfix: revert Friday deploy, login restored` | 47 |
| 3 | `fix: deploy broke prod login; rolled back at 5pm` | 50 |
| 4 | `hotfix: Friday deploy broke checkout; reverted` | 45 |
| 5 | `fix: revert Friday's deploy — login works again` | 47 |
| 6 | `hotfix: rollback the 5pm deploy, login restored` | 47 |

## Picked

> `fix: Friday deploy broke login; reverted` — 40 chars

## Rationale (tied to the judge brief)

- **Real commit subject, about this hotfix.** `fix:` prefix, imperative
  `reverted`, semicolon separating break from fix — it reads like a line
  a staff engineer actually pushed at 5 PM on a Friday, not a slogan.
- **Sharpness.** 40 chars, 7 words. A tired engineer scanning the log
  learns the whole story at a glance: what broke (login, broken by the
  Friday deploy) and that it is fixed (reverted).
- **Names the break and the fix.** "Friday deploy broke login" is the
  break; "reverted" is the fix — the canonical Friday hotfix move,
  undoing the bad deploy rather than patching forward into the weekend.
- **Humour from the hour itself.** The joke is the situation every
  engineer recognises — the Friday deploy that broke login — not a pun
  bolted on. "Friday" does the work; no exclamation mark, no ticket
  noise, no explaining.
- **Restraint.** No filler, no "please", no ticket id, no exclamation.
  Shorter than every other candidate while saying strictly more about
  the break.

Why not the others: #2/#6 say "login restored" but never say the deploy
broke it (weaker on the break); #3 adds "at 5pm" as filler and is 10
chars longer; #4 names checkout, a less canonical Friday casualty than
login; #5's em dash and "works again" are chatty, not log-grade.
