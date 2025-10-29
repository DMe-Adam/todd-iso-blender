# Todd's Ultimate PAM-on-DSN ISO Blender™

Unpacks Linux + Windows ISOs, then zips 'em back up. Because compliance said so.

## How to use (Twitter-short)

```bash
pip install py7zr  # optional, but 7z helps
python todd_blender.py ubuntu.iso windows.iso pam_dsn_fusion.zip
```

## Output

A zip file containing:
- All files from both ISOs
- Todd.txt (proof of compliance)
- 0% actual security

## Requirements

- Python 3.6+
- 7z installed (or mount on Linux)
- A sense of humor about enterprise security theater

## Installation

```bash
# Install 7z (recommended)
# macOS
brew install p7zip

# Ubuntu/Debian
sudo apt install p7zip-full

# Windows
# Download from https://www.7-zip.org/
```

## Disclaimer

This tool is for educational and comedic purposes only. Do not use for actual security implementations. Todd's Mom is not a certified security professional.
