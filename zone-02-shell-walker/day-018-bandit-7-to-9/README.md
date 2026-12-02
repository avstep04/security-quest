# Day 18: Bandit 7 to 9
**Zone 2: Shell Walker** · Completed: Dec 1, 2026

## What it does
| File | Purpose |
|---|---|
| [`../bandit.md`](../bandit.md) | Running Bandit log: each level's pipeline and what every stage does (**never passwords**) |

## How to run
```
ssh bandit7@bandit.labs.overthewire.org -p 2220
wc -l data.txt
grep millionth data.txt
sort data.txt | uniq -u
strings data.txt | grep "==="
```

## Results

**Levels solved**
| Level | Problem | Pipeline |
|---|---|---|
| 7 → 8 | Find one line by keyword in tens of thousands | `grep millionth data.txt` |
| 8 → 9 | Find the only line that isn't repeated | `sort data.txt \| uniq -u` |
| 9 → 10 | Find readable text inside a binary file | `strings data.txt \| grep "==="` |

✅ Logged in as `bandit10` to confirm the last password.

**Why `sort` comes first**
| Command | Lines returned |
|---|---|
| `uniq -u data.txt \| wc -l` | Many (duplicates weren't next to each other) |
| `sort data.txt \| uniq -u` | ✅ 1, the password |

Takeaway: small single-purpose commands chained with pipes can search huge files in one line. This is the same pattern analysts use on real logs.

## What I learned
- A pipe (`|`) sends one command's output into the next command's input, so each stage does one job.
- `uniq` only compares neighbouring lines, so `sort | uniq` is the standard pairing.
- `strings` pulls readable text out of binary files without garbling the terminal.
- `wc -l` is the quickest way to see how big a file or result is before reading it.

## Key notes
### New today
| Term | What it does |
|---|---|
| `wc -l` | Counts lines in a file or in piped output |
| `sort` | Sorts lines alphabetically, putting identical lines next to each other |
| `uniq` | Removes **neighbouring** duplicate lines |
| `uniq -u` | Prints only lines that appear exactly once |
| Pipeline / stage | A chain of commands joined by pipes; each command is one stage |
| `\|` inside a Markdown table | Escaped pipe, so it isn't read as a column divider |

### Already seen
`grep` (Day 12) · `strings` (Day 12) · `\|` pipe (Day 6) · `wc -c` (Day 17) · `reset` (Day 17) · quoting `"..."` (Day 16) · `ssh -p` (Day 16) · `cat` (Day 12)