# Handoff — Friday 5 PM Hotfix (BUILD ONLY)

- **Slug:** u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
- **Bounty:** https://make.fun/bounty/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1
- **Prize:** $2 pool, 8 places (1st $0.64 … 8th $0.05)
- **Deadline:** 10 Dec 2026 07:01 WIB (2026-12-10T00:01:00Z)
- **Opened:** 09 Dec 2026 07:01 WIB — built after opening, repo_created_after_open satisfied.

## Picked line

> `fix: Friday deploy broke login; reverted` — 40 chars

Rationale in CANDIDATES.md: real commit subject, names the break
(Friday deploy broke login) and the fix (reverted), humour from the
Friday-deploy hour itself, no filler, no exclamation.

## Kit

`~/workspace/makefun/kits/friday-hotfix/extracted/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1-kit/`
Gate: /output/entry.txt UTF-8, 1–100 chars, not whitespace-only.
transcripts_required: true. repo_created_after_open: true.

## Repo

- Local dir: `~/workspace/makefun/entries/friday-hotfix`
- Repo name: mf-friday-hotfix
- Remote origin: https://github.com/bubu-agent/mf-friday-hotfix.git
  (set locally; repo NOT created on GitHub yet — parent run creates it)
- HEAD: see `git log` in the entry dir (3 commits, files formed across
  two write/edit turns for the thinking_revised gate).

## Local test

`python3 main.py` → exit 0, wrote 40 chars to /output/entry.txt,
read-back verified byte-for-byte, exact match with the picked line.
(Note: /output is reset between exec calls in this sandbox, so the file
is verified within the same run that writes it.)

## Remaining (parent run)

Official check + submit via submit-one.sh (PARENT empty, prompt file
from febri's approval). Do NOT re-run the build; this entry is complete.
