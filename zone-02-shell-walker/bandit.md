# OverTheWire Bandit log
The command that solved each level and why it works. **Passwords are never recorded here.**

Server: `bandit.labs.overthewire.org` · Port: `2220` · Login: `ssh banditN@bandit.labs.overthewire.org -p 2220`

## Day 16: Levels 0 to 3
| Level | Goal | Command that solved it | Why it works |
|---|---|---|---|
| 0 | Log in over SSH on a non-standard port | `ssh bandit0@bandit.labs.overthewire.org -p 2220` | `-p` picks the port (SSH defaults to 22). Typed `yes` to trust the host key on first connect |
| 0 → 1 | Password in `readme` | `cat readme` | `cat` prints a file's contents to the screen |
| 1 → 2 | Password in a file named `-` | `cat ./-` | A bare `-` means "read from the keyboard"; `./-` makes it a file path |
| 2 → 3 | Password in a file with spaces in its name (`--spaces in this filename--`) | `cat "./--spaces in this filename--"` | Quotes keep the spaces in one name; `./` stops the leading `--` from being read as an option (`cat -- "<name>"` also works) |
| 3 → 4 | Password in a hidden file in `inhere` | `ls -la inhere` then `cat "inhere/...Hidden file"` | `-a` shows files starting with `.`, which plain `ls` hides |

**Mistake I learned from:** I tried `read -` on level 1. `read` stores typed input in a variable; it doesn't print files. `cat` is the right tool.

## Day 17: Levels 4 to 6
| Level | Goal | Command that solved it | Why it works |
|---|---|---|---|
| 4 → 5 | Only human-readable file in `inhere` | `file ./inhere/*` then `cat ./inhere/-file07` | `file` identifies each file's type from its contents; only `-file07` was plain `ASCII text` |
| 5 → 6 | Human-readable, 1033 bytes, not executable | `find inhere -type f -size 1033c ! -executable` → `inhere/maybehere07/.file2` | Filters by type, exact byte size (`c`) and not executable (`!`), across every subfolder |
| 6 → 7 | Somewhere on the server, user bandit7, group bandit6, 33 bytes | `find / -user bandit7 -group bandit6 -size 33c 2>/dev/null` | Searches the whole server by owner and size; `2>/dev/null` hides hundreds of "Permission denied" errors |

**My Python version:** [`find_files.py`](day-017-bandit-4-to-6/find_files.py) solved level 5 → 6 on the server with `--size 1033 --not-executable --text` and found the same file as `find`: `inhere/maybehere07/.file2`.

**Mistakes I learned from:**
- I ran `ssh` from inside the Bandit server instead of from my PC. The prompt (`bandit4@bandit`) and the `127.0.0.1` in the host-key warning showed I was connecting to the same machine, so I answered `no`.
- My first `bandit6` login failed: I had copied trailing spaces from a padded file. Double-clicking selects exactly one word, which is the safe way to copy a password.

## Day 18: Levels 7 to 9
| Level | Goal | Command / pipeline | What each stage does |
|---|---|---|---|
| 7 → 8 | Password next to the word `millionth` in `data.txt` | `grep millionth data.txt` | `grep` prints only lines containing the word, out of tens of thousands |
| 8 → 9 | The only line in `data.txt` that appears exactly once | `sort data.txt \| uniq -u` | `sort` puts duplicates side by side; `uniq -u` keeps only lines that aren't repeated |
| 9 → 10 | A human-readable string after several `=` in a mostly binary file | `strings data.txt \| grep "==="` | `strings` pulls readable text out of binary; `grep` keeps only lines containing `===` |

**Why `sort` before `uniq`:** without `sort`, `uniq -u` returns many lines, because it only compares neighbouring lines. Sorting brings the duplicates together so only the true one-off is left.

## Day 19: Levels 10 to 12
| Level | Goal | Command / pipeline | What each stage does |
|---|---|---|---|
| 10 → 11 | `data.txt` is Base64-encoded | `base64 -d data.txt` | `-d` decodes Base64. It's encoding, not encryption, so anyone can reverse it |
| 11 → 12 | Every letter rotated 13 places (ROT13) | `tr 'A-Za-z' 'N-ZA-Mn-za-m' < data.txt` | `tr` swaps each letter for the one 13 places along; `<` feeds the file in |
| 12 → 13 | Hexdump of a file compressed many times | `cd $(mktemp -d)` · `xxd -r ~/data.txt > data` · then `file` + `gunzip` / `bunzip2` / `tar xf` per layer | `xxd -r` turns the hexdump back into bytes; `file` names each layer so you know which tool undoes it |

**My Python version:** [`unpeel.py`](day-019-bandit-10-to-12/unpeel.py) reversed the hexdump and peeled every gzip / bzip2 / tar layer on the server in one command: `python3 unpeel.py ~/data.txt --hexdump`.

**Mistake I learned from:** I ran `python3 unpeel.py` on my PC after copying it to the server. The prompt shows which machine you're on, and the script runs where the file is.