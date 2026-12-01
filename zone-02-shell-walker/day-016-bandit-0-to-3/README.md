# Day 16: Bandit 0 to 3
**Zone 2: Shell Walker** · Completed: Dec 1, 2026

## What it does
| File | Purpose |
|---|---|
| [`../bandit.md`](../bandit.md) | My running OverTheWire Bandit log: the command that solved each level and why it works (**never the passwords**) |

## How to run
```
ssh bandit0@bandit.labs.overthewire.org -p 2220
```
Each level's password unlocks the next user (`bandit1`, `bandit2`, ...). Passwords are kept privately, outside the repo.

## Results

**Levels solved**
| Level | Trick | Solved with |
|---|---|---|
| 0 | SSH on a non-standard port | `ssh ... -p 2220` |
| 0 → 1 | Read a file | `cat readme` |
| 1 → 2 | File named `-` | `cat ./-` |
| 2 → 3 | Spaces **and** leading dashes in a name | `cat "./--spaces in this filename--"` |
| 3 → 4 | Hidden file | `ls -la inhere` |

✅ Logged in as `bandit4` to confirm the last password.

Takeaway: the shell decides what's an option, a filename or a special symbol before the command even runs. Quoting, `./` and `--` force it to treat input as plain data.

## What I learned
- SSH saves a server's host key on first connect (trust on first use) and warns if it ever changes, which protects against impostor servers.
- A lone `-` means "read from the keyboard" to most commands, and names starting with `-` look like options. `./name` or `--` fixes both.
- Quotes keep a name with spaces together. Tab completion escapes spaces automatically.
- Files starting with `.` are hidden from plain `ls`. Responders run `ls -la` because attackers hide files the same way.

## Key notes
### New today
| Term | What it does |
|---|---|
| OverTheWire Bandit | Free Linux wargame played over SSH |
| `ssh user@host` | Log in to a remote machine securely |
| `-p 2220` (ssh) | Connect on a non-standard port (SSH defaults to 22) |
| Host key / fingerprint | A server's unique ID that SSH checks on every connection |
| Trust on first use (TOFU) | SSH trusts a new server once, then warns if its key changes |
| `known_hosts` | File where SSH saves fingerprints of servers you've trusted |
| `exit` | Log out of the remote server |
| `user@host:~$` | Linux prompt: who you are, which machine, which folder |
| `read` | Bash command that reads typed input into a variable (not for files) |
| `-` as a filename | Means "standard input" (the keyboard) to most commands |
| `--` | "End of options": everything after it is a filename |
| Quoting `"..."` | Keeps text with spaces as one argument |
| `\ ` (backslash-space) | Escapes a single space in a name |
| Hidden file (dotfile) | Name starts with `.`; plain `ls` doesn't show it |
| `ls -la` / `-l` / `-a` | Long listing of all files / details / include hidden |
| `.` / `..` | This folder / the parent folder |

### Already seen
`ls` / `cat` (Day 12) · `./program` (Day 12) · `~` home folder (Day 12) · `sshd` (Day 6) · Tab completion (Day 15) · Ctrl+C / `KeyboardInterrupt` (Day 7) · input validation (Day 7) · argument injection (Day 10)