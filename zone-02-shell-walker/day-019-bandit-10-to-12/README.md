# Day 19: Bandit 10 to 12
**Zone 2: Shell Walker** · Completed: Dec 3, 2026

## What it does
| File | Purpose |
|---|---|
| `unpeel.py` | Detects each layer by its magic bytes and peels gzip / bzip2 / tar (and an optional `xxd` hexdump) until plain text, all in memory |
| [`../bandit.md`](../bandit.md) | Running Bandit log: commands and pipelines that solved each level (**never passwords**) |

## How to run
```
python unpeel.py <file>
python unpeel.py data.txt --hexdump      # input is an xxd hexdump (Bandit 12)
```
On the Bandit server: `cd $(mktemp -d)`, copy the script up with `scp -P 2220 unpeel.py bandit12@bandit.labs.overthewire.org:/tmp/<folder>/`, then `python3 unpeel.py ~/data.txt --hexdump`.

## Results

**Levels solved**
| Level | Disguise | Undone with |
|---|---|---|
| 10 → 11 | Base64 | `base64 -d` |
| 11 → 12 | ROT13 | `tr 'A-Za-z' 'N-ZA-Mn-za-m'` |
| 12 → 13 | Hexdump + many gzip / bzip2 / tar layers | `xxd -r`, then my `unpeel.py` |

✅ Logged in as `bandit13` to confirm the last password.

**unpeel.py**
| Test | Result |
|---|---|
| Local test: 8-layer gzip/bzip2/tar stack, hexdumped like Bandit's | ✅ Peeled all 8 layers to the hidden text |
| Bandit level 12 on the server | ✅ Reversed the hexdump and peeled every layer in one command |

Takeaway: every file format announces itself in its first few bytes. Read those **magic bytes** and you can unwrap anything, which is how malware analysts get through layers of packing.

## What I learned
- Base64 and ROT13 hide nothing. They're reversible by anyone, so never mistake them for security.
- `file` identifies formats from **magic bytes**: gzip starts `1f 8b`, bzip2 starts `BZh`, and tar has `ustar` at byte 257.
- Never extract untrusted archives to disk blindly: a crafted tar can write to `../../` paths (**tar slip**). My script reads archives in memory only.
- Limit how deep you unpack (`MAX_LAYERS`), because an **archive bomb** can nest endlessly.
- Check the prompt before running anything: the script runs on the machine where the file is.

## Key notes
### New today
| Term | What it does |
|---|---|
| `base64 -d` | Decodes Base64 on Linux |
| `tr 'A-Z' '...'` | Translates characters one-for-one (here: ROT13) |
| `<` / `>` | Feed a file **into** a command / write output **to** a file |
| `$(command)` | Runs a command and uses its output in place |
| `pwd` (command) | Prints the folder you're in |
| `cp` | Copies a file |
| `head -3` | Shows the first 3 lines |
| Hexdump | Bytes written as hex, with a text preview |
| `xxd -r` | Reverses a hexdump back into the original bytes |
| `gzip` / `gunzip` | Compress / decompress `.gz` files |
| `bzip2` / `bunzip2` | Compress / decompress `.bz2` files |
| `tar xf` | Extract files from a tar archive |
| Magic bytes | The first bytes of a file that identify its format |
| `nano` | Simple text editor in the terminal (Ctrl+O save, Ctrl+X exit) |
| Backend servers | One hostname spread across several machines (`backend: gibson-0`) |
| `import gzip` / `gzip.decompress()` | Decompress gzip data in Python |
| `import bz2` / `bz2.decompress()` | Decompress bzip2 data in Python |
| `import tarfile` / `tarfile.open(fileobj=...)` | Read tar archives in Python |
| `.extractfile(member).read()` | Read one file from a tar into memory |
| `io.BytesIO(data)` | Makes bytes act like a file |
| `bytearray()` | A bytes value you can add to |
| `data[257:262]` | Slicing bytes at a fixed position |
| `RuntimeError` | General "something went wrong" error |
| Tar slip / path traversal | Archive entries that write outside the target folder |
| Archive bomb | Nested or huge archives built to crash tools |

### Already seen
`bytes.fromhex()` (Day 3) · `b"..."` bytes (Day 5) · `.decode()` (Day 3) · Base64 / ROT13 (Day 3) · `file` (Day 17) · `mktemp -d` (Day 17) · `scp -P` (Day 17) · `/tmp` (Day 17) · `yield` (Day 17) · `raise` (Day 15) · `mv` / `rm` (Day 12) · `cd ~` (Day 1) · `with open(path, "rb")` (Day 2)