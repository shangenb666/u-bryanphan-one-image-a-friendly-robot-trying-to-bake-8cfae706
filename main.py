"""A Friendly Robot Trying to Bake Bread.

Entry for make.fun bounty
u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706.
Copies the bundled wordless 1024x1024 illustration to
/output/entry.png (MAKEFUN_OUTPUT_DIR overrides the output
directory for local tests). Standard library only, no network.
"""

import os
import shutil
import sys

TITLE = "A Friendly Robot Trying to Bake Bread"
SLUG = "u-bryanphan-one-image-a-friendly-robot-trying-to-bake-8cfae706"
EXPECTED = (1024, 1024)
MAX_BYTES = 1024 * 1024


def bundled_image():
    """The picture ships beside this program in the repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def verify_png(path):
    """Check the gate locally: whole PNG, 1024x1024, at most 1 MiB."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        raise ValueError("bundled image is not a PNG")
    size = (int.from_bytes(head[16:20], "big"),
            int.from_bytes(head[20:24], "big"))
    if size != EXPECTED:
        raise ValueError(f"expected {EXPECTED}, got {size}")
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError("bundled image exceeds the 1 MiB gate")
    with open(path, "rb") as fh:
        fh.seek(-12, os.SEEK_END)
        if fh.read()[4:8] != b"IEND":
            raise ValueError("bundled image is truncated (no IEND)")


def main():
    src = bundled_image()
    if not os.path.isfile(src):
        print(f"missing bundled image: {src}", file=sys.stderr)
        return 1
    verify_png(src)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(src, dst)
    try:
        os.chmod(dst, 0o644)
    except PermissionError:
        pass
    print(f"{TITLE} -> {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
