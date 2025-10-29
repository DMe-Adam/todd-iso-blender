#!/usr/bin/env python3
"""
Todd's Ultimate PAM-on-DSN ISO Blender™
Unpacks Linux + Windows ISOs, then zips 'em back up.
Because compliance said so.

Usage:
    python todd_blender.py ubuntu.iso windows.iso output.zip
"""

import sys
import os
import zipfile
import tempfile
from pathlib import Path

def extract_iso(iso_path, extract_dir):
    """Extract ISO using 7z (must be in PATH) or fallback to mount (Linux only)."""
    try:
        import subprocess
        # Try using 7z (cross-platform)
        result = subprocess.run(
            ["7z", "x", str(iso_path), f"-o{extract_dir}", "-y"],
            capture_output=True, check=True
        )
        print(f"Extracted {iso_path} with 7z")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("7z failed or not found. Trying mount (Linux only)...")
        if not os.uname().sysname == "Linux":
            raise RuntimeError("Mount only works on Linux. Install 7z or use WSL.")

        os.makedirs("/mnt/iso", exist_ok=True)
        subprocess.run(["sudo", "mount", "-o", "loop", str(iso_path), "/mnt/iso"], check=True)
        subprocess.run(["rsync", "-a", "/mnt/iso/", extract_dir + "/"], check=True)
        subprocess.run(["sudo", "umount", "/mnt/iso"], check=True)
        print(f"Extracted {iso_path} via mount")
        return True

def main(linux_iso, windows_iso, output_zip):
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        linux_dir = tmp_path / "linux_iso"
        windows_dir = tmp_path / "windows_iso"
        linux_dir.mkdir()
        windows_dir.mkdir()

        print("Blending ISOs... please wait (and question your life choices)")

        extract_iso(linux_iso, linux_dir)
        extract_iso(windows_iso, windows_dir)

        # Add a Todd.txt for compliance
        todd_file = tmp_path / "Todd.txt"
        todd_file.write_text(
            "PAM on DSN achieved via ISO fusion.\n"
            "Security: 100% (in another dimension)\n"
            "Signed: Todd's Mom\n"
        )

        # Zip everything
        print(f"Compressing into {output_zip}...")
        with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zf:
            for root, _, files in os.walk(tmp_path):
                for f in files:
                    full_path = Path(root) / f
                    arcname = full_path.relative_to(tmp_path)
                    zf.write(full_path, arcname)

    print(f"Done! {output_zip} is now enterprise-ready.")
    print("   Next step: serve chilled with a side of audit tears.")

if __name__ == "__main__":
    if len(sys.argv) != 4:
        print(__doc__)
        sys.exit(1)

    main(sys.argv[1], sys.argv[2], sys.argv[3])
