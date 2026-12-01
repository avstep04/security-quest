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
| 3 → 4 | Password in a hidden file in `inhere` | `ls -la inhere` then `cat inhere/...Hidden file` | `-a` shows files starting with `.`, which plain `ls` hides |

## Day 17: Levels 4 to 6
| Level | Goal | Command that solved it | Why it works |
|---|---|---|---|
| 4 → 5 | Only human-readable file in `inhere` | | |
| 5 → 6 | Human-readable, 1033 bytes, not executable | | |
| 6 → 7 | Somewhere on the server, user bandit7, group bandit6, 33 bytes | | |

**My Python version:** [`find_files.py`](day-017-bandit-4-to-6/find_files.py) solved level 5 → 6 on the server with `--size 1033 --not-executable --text`.


**Mistake I learned from:** I tried `read -` on level 1. `read` stores typed input in a variable; it doesn't print files. `cat` is the right tool.