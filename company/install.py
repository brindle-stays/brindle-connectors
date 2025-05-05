"""Put the company's rules on this computer: sudo python3 company/install.py

--traffic   also send all model traffic through the company's gateway
--remove    take everything away again
Windows: the same in a terminal that you started as administrator, without sudo.
"""
import platform
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).parent
PLACE = Path({"Darwin": "/Library/Application Support/ClaudeCode",
              "Windows": r"C:\Program Files\ClaudeCode"}.get(
                  platform.system(), "/etc/claude-code"))
RULES, MORE = PLACE / "managed-settings.json", PLACE / "managed-settings.d"
OURS = [RULES, MORE / "20-traffic.json"]


def install(traffic):
    MORE.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "managed-settings.json", RULES)
    if traffic:
        shutil.copyfile(HERE / "traffic" / "20-traffic.json", OURS[1])
    for file in OURS:
        if file.exists():
            file.chmod(0o644)  # everybody reads it, only an administrator writes it
            print(f"in force: {file}")


def remove():
    for file in OURS:
        if file.exists():
            file.unlink()
            print(f"removed:  {file}")
    for folder in (MORE, PLACE):  # only when nothing of somebody else is inside
        if folder.exists() and not any(folder.iterdir()):
            folder.rmdir()


if __name__ == "__main__":
    remove() if "--remove" in sys.argv else install("--traffic" in sys.argv)
