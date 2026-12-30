"""
Compile desktop/ui/css/app.css with the pinned Tailwind standalone CLI.

The CLI is downloaded once into .cache/ and checked against its SHA-256.
This runs on developer and build machines only, never on an end user's.
Set TAILWINDCSS to the path of an existing CLI to skip the download.
"""

import hashlib
import os
import platform
import stat
import subprocess
import sys
import urllib.request
from pathlib import Path

VERSION = "4.3.5"
ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "desktop" / "ui" / "css" / "app.css"
OUTPUT = ROOT / "desktop" / "ui" / "static" / "css" / "app.css"
CHECKSUMS = {
    "tailwindcss-windows-x64.exe": (
        "2803583268c53f4713e89943e211081fddb186c0a4a7d07b5c342c6ae853ec95"
    ),
    "tailwindcss-linux-x64": (
        "e47695cee3f0d90623a91f3939b08bdee610eb5ad99340adff9d4145b284d6cc"
    ),
}


def _cli():
    "Path of the Tailwind CLI, downloading it if needed."
    if os.environ.get("TAILWINDCSS"):
        return Path(os.environ["TAILWINDCSS"])
    windows = platform.system() == "Windows"
    name = "tailwindcss-windows-x64.exe" if windows else "tailwindcss-linux-x64"
    path = ROOT / ".cache" / "tailwind" / VERSION / name
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        url = f"https://github.com/tailwindlabs/tailwindcss/releases/download/v{VERSION}/{name}"
        partial = path.with_suffix(".part")
        urllib.request.urlretrieve(url, partial)
        partial.replace(path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != CHECKSUMS[name]:
        path.unlink()
        sys.exit(f"Checksum mismatch for {name}; deleted. Run again.")
    path.chmod(path.stat().st_mode | stat.S_IEXEC)
    return path


def main():
    "Build the stylesheet."
    subprocess.run(
        [str(_cli()), "-i", str(SOURCE), "-o", str(OUTPUT), "--minify"], check=True
    )


if __name__ == "__main__":
    main()
