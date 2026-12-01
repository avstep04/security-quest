"""A Python version of `find`: walk a folder and filter files by size, type and owner."""

import argparse
import os
import sys


def is_human_readable(path, sample=1024):
    """True if the start of the file decodes as printable text."""
    try:
        with open(path, "rb") as f:
            data = f.read(sample)
        text = data.decode("utf-8")
    except (OSError, UnicodeDecodeError):
        return False
    return all(ch.isprintable() or ch in "\n\r\t" for ch in text)


def owner_name(path):
    """Linux/macOS only: the username that owns the file."""
    import pwd  # not available on Windows
    return pwd.getpwuid(os.stat(path).st_uid).pw_name


def group_name(path):
    import grp  # not available on Windows
    return grp.getgrgid(os.stat(path).st_gid).gr_name


def matches(path, args):
    try:
        if args.size is not None and os.path.getsize(path) != args.size:
            return False
        if args.not_executable and os.access(path, os.X_OK):
            return False
        if args.user and owner_name(path) != args.user:
            return False
        if args.group and group_name(path) != args.group:
            return False
    except OSError:  # permission denied, file vanished, etc.
        return False
    if args.text and not is_human_readable(path):
        return False
    return True


def find(root, args):
    for dirpath, dirnames, filenames in os.walk(root):
        for name in filenames:
            path = os.path.join(dirpath, name)
            if matches(path, args):
                yield path


def main():
    p = argparse.ArgumentParser(description="Find files like `find`, in Python")
    p.add_argument("root", help="folder to search")
    p.add_argument("--size", type=int, help="exact size in bytes (find -size Nc)")
    p.add_argument("--not-executable", action="store_true", help="(find ! -executable)")
    p.add_argument("--text", action="store_true", help="only human-readable files")
    p.add_argument("--user", help="owner username (find -user), Linux only")
    p.add_argument("--group", help="group name (find -group), Linux only")
    args = p.parse_args()

    if (args.user or args.group) and sys.platform == "win32":
        sys.exit("--user and --group only work on Linux/macOS")

    count = 0
    for path in find(args.root, args):
        print(path)
        count += 1
    print(f"{count} match(es)", file=sys.stderr)


if __name__ == "__main__":
    main()