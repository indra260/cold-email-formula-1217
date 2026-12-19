# Saw What Changed — Cold-Email Subject Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/indra260/cold-email-formula-1217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/indra260/cold-email-formula-1217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

Entry for the make.fun bounty "The Cold-Email Subject Line Formula":
one reusable fill-in formula plus one filled example, under 40 words
in total, written so a busy stranger opens the email.

## The entry

```
Formula: [First name], saw [what just changed] — [similar company]: [measured result] in [weeks]?
Example: Maya, saw clinic #2 opened — Bright Dental: 91% of new chairs filled in 5 weeks?
```

## Why it works

- The slot labels are instructions, not placeholders: they tell the
  sender to research a first name, a recent change, a similar company,
  a measured result, and how many weeks it took.
- The trigger and the result are causally linked — a second clinic
  opens, so filling its new chairs is the exact problem the recipient
  now has.
- The example reads at a glance: one name, one change, one peer, one
  number, one timeframe, ending in a question.

## Run

```
python3 -P -s main.py
```

Writes the two-line entry to `/output/entry.txt` (187 characters,
31 words), with built-in guards for the character gate, the word
limit, the five formula slots, and a bracket-free example.

## License

MIT — see `LICENSE`.
