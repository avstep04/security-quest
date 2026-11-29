# Day 15: BOSS: SecKit v0.1
**Zone 1: Python Arsenal** · Completed: Nov 29, 2026

🏆 **Zone 1 boss.** Packaged my Days 2–11 scripts into one installable, tested command-line tool.

**Repo:** [github.com/avstep04/seckit](https://github.com/avstep04/seckit)

![SecKit demo](https://github.com/avstep04/seckit/raw/main/docs/demo.png)

## What it does
| Command | Built on |
|---|---|
| `seckit hash` | Day 2: SHA-256 checksum verification |
| `seckit decode` | Day 3: multi-layer hex / Base64 / URL decoding |
| `seckit scan` | Days 7–8: threaded port scanner, localhost allowlist |
| `seckit headers` | Day 9: HTTP security header grading |
| `seckit logs` | Day 6: SSH brute-force detection |

## How to run
```
cd C:\Users\Andrew\code\seckit
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
seckit --help
pytest -v
```

## Results
**Build**
| Check | Result |
|---|---|
| `pytest` | ✅ 28 passed in 0.10s |
| `seckit scan scanme.nmap.org` | ✅ Refused by the allowlist inside the library |
| `seckit scan 127.0.0.1` | Found 135 (RPC endpoint mapper) and 445 (SMB), normal Windows services |
| `seckit headers https://github.com` | 80/100, grade B (`unsafe-inline` in CSP, no Permissions-Policy) |

**Bugs I found during the demo and fixed**
| Bug | Fix |
|---|---|
| Refused scan printed "Scanning…" first | Moved the message after the allowlist check, so the output is honest |
| A missing file crashed with a traceback | Caught `OSError`, printed a one-line message, exit code 2, plus a **regression test** |

Takeaway: separating the library (returns results) from the CLI (prints) made everything testable. 28 tests run in under a second with no network.

## What I learned
- Return, don't print: functions that return values can be tested, and printing belongs in one place (the CLI).
- Put security checks where they can't be skipped: the scan allowlist lives in `scan()`, not just in the command line.
- A virtual environment keeps each project's packages separate, and `pip install -e .` turns a folder into a real command.
- Every bug fix gets a regression test, so it can't quietly come back.

## Key notes
### New today
| Term | What it does |
|---|---|
| Package / `__init__.py` | A folder Python can import; `__init__.py` marks it |
| `__version__` | The package's version string |
| `__main__.py` / `python -m seckit` | Lets a package run as a program |
| `pyproject.toml` | Project settings: name, version, dependencies, commands |
| `[project.scripts]` | Creates a command (`seckit`) that runs a Python function |
| Virtual environment / `python -m venv .venv` | A private, per-project set of Python packages |
| `.venv\Scripts\Activate.ps1` | Turns the venv on; the prompt shows `(.venv)` |
| `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` | Lets my own scripts run; downloaded ones must be signed |
| `Get-ExecutionPolicy -List` | Shows the policy at each scope |
| `pip install -e ".[dev]"` | Editable install, plus the dev extras (pytest) |
| Subcommands / `add_subparsers()` | One command, several actions (`seckit hash`, `seckit scan`) |
| `set_defaults(func=...)` | Attaches a handler function to each subcommand |
| `action="version"` | Adds a `--version` flag |
| Exit codes | 0 OK, 1 found something, 2 refused or invalid |
| `raise` | Creates an error on purpose |
| `PermissionError` | Error for "not allowed" |
| Chained comparison | `1 <= first <= last <= 65535` checks all at once |
| `e.strerror` | The plain-English reason inside an `OSError` |
| `CaseInsensitiveDict` | Dictionary where `Server` and `server` are the same key |
| `*` unpacking in a tuple | `("name", *pair)` spreads a pair into a longer tuple |
| Docstring (`"""..."""`) | Built-in description at the top of a module or function |
| pytest / `pytest -v` | Test runner / verbose list of each test |
| `assert` | Test check: fails if the statement is false |
| `pytest.raises(Error)` | Test that code raises the expected error |
| `@pytest.mark.parametrize` | Runs one test with many inputs |
| `tmp_path` / `capsys` | Pytest fixtures: a temporary folder / captured printed output |
| Port 0 | Asks the OS for any free port |
| Regression test | A test that stops a fixed bug from returning |
| Library vs CLI separation | Logic returns results; only the CLI prints |
| Tab completion | Press Tab to finish a file or folder name |
| `New-Item` / `-ItemType Directory` | Create files / a folder (PowerShell) |
| `cls` | Clear the terminal |
| Ports 135 / 445 | Windows RPC endpoint mapper / SMB file sharing |
| MIT License | Permissive open-source license: use freely with credit |
| Pinned repositories | Repos featured at the top of a GitHub profile |

### Already seen
`if __name__ == "__main__":` (Day 2) · `hmac.compare_digest()` (Day 2) · `x, y = f()` (Day 3) · `binascii.Error` (Day 3) · `python -m pip install` (Day 5) · input validation (Day 7) · scope / allowlist (Day 8) · `ThreadPoolExecutor` (Day 8) · `OSError` (Day 8) · defense in depth (Day 10) · `sys.exit()` (Day 14) · `enumerate(start=1)` (Day 14) · `python -c` (Day 14) · `.gitignore` (Day 1) · gitleaks pre-commit hook (Day 11)