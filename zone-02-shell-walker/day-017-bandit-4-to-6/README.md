# Day 17: Bandit 4 to 6
**Zone 2: Shell Walker** · Completed: Dec 1, 2026

## What it does
| File | Purpose |
|---|---|
| `find_files.py` | A Python version of `find`: walks a folder with `os.walk` and filters by exact size, not-executable, human-readable text, owner and group |
| [`../bandit.md`](../bandit.md) | Running Bandit log: commands that solved each level (**never passwords**) |

## How to run
```
python find_files.py <folder> --size 1033 --not-executable --text
python3 find_files.py / --user bandit7 --group bandit6 --size 33     # Linux only
```
To run it on the Bandit server: make a scratch folder with `mktemp -d`, copy the script up with `scp -P 2220 find_files.py banditN@bandit.labs.overthewire.org:/tmp/<folder>/`, then run it with `python3`.

## Results

**Levels solved**
| Level | Property used | Tool |
|---|---|---|
| 4 → 5 | File **type** (only plain ASCII text) | `file ./inhere/*` |
| 5 → 6 | Size 1033 bytes, not executable | `find -type f -size 1033c ! -executable` |
| 6 → 7 | Owner bandit7, group bandit6, 33 bytes, anywhere on the server | `find / -user ... -group ... -size 33c 2>/dev/null` |

✅ Logged in as `bandit7` to confirm the last password.

**My Python tool on a real server**
| Check | Result |
|---|---|
| Copied to the server with `scp -P 2220` | ✅ (first copy was 0 bytes because the file wasn't saved, caught with `wc -c`) |
| `python3 find_files.py inhere --size 1033 --not-executable --text` | ✅ `inhere/maybehere07/.file2`, the same single file as `find` |

Takeaway: you don't need a file's name to find it. Type, size and owner are enough, which is how responders find planted files and how attackers find misconfigured ones.

## What I learned
- `find` filters by properties: `-type`, `-size` (with `c` for bytes), `-user`, `-group`, and `!` for "not."
- `2>` redirects error output; `/dev/null` throws it away. Searching `/` as a normal user produces hundreds of permission errors.
- `os.walk` is Python's `find`. My `--text` check is stricter than `find`, which can't tell text from binary on its own.
- Always check which machine the prompt says you're on before running `ssh`, and answer `no` to a host key you didn't expect.

## Key notes
### New today
| Term | What it does |
|---|---|
| `file <path>` | Identifies a file's type from its contents (ASCII text, data, ...) |
| `*` (wildcard) | Matches every file name in a folder |
| `reset` | Fixes a terminal garbled by binary output |
| `find <folder>` | Searches a folder and all its subfolders |
| `-type f` | Only regular files |
| `-size 1033c` | Exactly 1033 bytes (`c` = bytes; without it, 512-byte blocks) |
| `!` / `-executable` | "Not" / has execute permission |
| `-user` / `-group` | Filter by owner / group |
| `find /` | Search the whole system from the root folder |
| `2>/dev/null` | Send error messages into a black hole |
| `/dev/null` | Special file that discards anything written to it |
| `/tmp` | Shared folder anyone can write to |
| `mktemp -d` | Creates a private, randomly named scratch folder |
| `scp -P 2220 <file> user@host:<path>` | Copy a file to a server over SSH (capital `-P` for the port) |
| `wc -c` | Counts the bytes in a file |
| `python3` | How Python is run on Linux |
| `os.walk(root)` | Visits every folder under `root`, yielding (folder, subfolders, files) |
| `os.path.join()` | Builds a path with the right separator for the OS |
| `os.path.getsize()` | File size in bytes |
| `os.access(path, os.X_OK)` | True if the file is executable |
| `os.stat().st_uid` / `.st_gid` | Numeric owner / group IDs |
| `pwd` / `grp` modules | Turn user/group IDs into names (Linux/macOS only) |
| `yield` / generator | Hands back results one at a time instead of building a whole list |
| `print(..., file=sys.stderr)` | Prints to error output, keeping normal output clean |
| `sys.platform` | Which OS Python is running on (`"win32"`, `"linux"`) |

### Already seen
`with open(path, "rb")` (Day 2) · `.decode()` / `UnicodeDecodeError` (Day 3) · `.isprintable()` (Day 3) · `type=int` (Day 6) · `action="store_true"` (Day 7) · `127.0.0.1` / localhost (Day 7) · `.stdout` / `.stderr` (Day 10) · `ssh -p` / host keys / TOFU (Day 16) · `./name` for dash files (Day 16) · `ls` / `cat` (Day 12) · Tab completion (Day 15)