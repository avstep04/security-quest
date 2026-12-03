"""Peel nested gzip / bzip2 / tar layers (and an optional xxd hexdump) until plain text."""

import argparse
import bz2
import gzip
import io
import sys
import tarfile

MAX_LAYERS = 50  # stop runaway or malicious "archive bombs"


def from_hexdump(text):
    """Reverse an `xxd` hexdump: keep only the hex columns of each line."""
    data = bytearray()
    for line in text.splitlines():
        if ":" not in line:
            continue
        hex_part = line.split(":", 1)[1][:40]  # 8 groups of 4 hex digits, plus spaces
        data += bytes.fromhex(hex_part.replace(" ", ""))
    return bytes(data)


def detect(data):
    """Identify the format from its magic bytes (the first bytes of the file)."""
    if data[:2] == b"\x1f\x8b":
        return "gzip"
    if data[:3] == b"BZh":
        return "bzip2"
    if data[257:262] == b"ustar":
        return "tar"
    return None


def untar(data):
    """Read the first file inside a tar archive, in memory. Never extracts to disk."""
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        for member in tar.getmembers():
            if member.isfile():
                return tar.extractfile(member).read()
    raise ValueError("tar archive has no files")


def peel(data):
    """Yield (format, data) for each layer removed."""
    for _ in range(MAX_LAYERS):
        kind = detect(data)
        if kind is None:
            return
        if kind == "gzip":
            data = gzip.decompress(data)
        elif kind == "bzip2":
            data = bz2.decompress(data)
        else:
            data = untar(data)
        yield kind, data
    raise RuntimeError(f"more than {MAX_LAYERS} layers: refusing to continue")


def main():
    p = argparse.ArgumentParser(description="Detect and decompress nested archives until plain text")
    p.add_argument("file")
    p.add_argument("--hexdump", action="store_true", help="input is an xxd hexdump (Bandit 12)")
    args = p.parse_args()

    with open(args.file, "rb") as f:
        data = f.read()
    if args.hexdump:
        data = from_hexdump(data.decode())
        print(f"Reversed hexdump: {len(data)} bytes")

    n = 0
    for n, (kind, data) in enumerate(peel(data), start=1):
        print(f"Layer {n}: {kind:<6} -> {len(data)} bytes")

    try:
        print(f"\nPeeled {n} layer(s). Result:\n{data.decode().strip()}")
    except UnicodeDecodeError:
        sys.exit(f"\nPeeled {n} layer(s), but the result isn't text (unknown format?)")


if __name__ == "__main__":
    main()