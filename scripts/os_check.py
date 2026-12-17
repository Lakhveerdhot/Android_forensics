
import sys
import os
import shutil
import subprocess

from scripts.report import REPORT
from utils import ROOT_DIR

OS_CHECK = sys.platform

if OS_CHECK.startswith("win"):
    SEP = "\\"
    BUNDLED_ADB = os.path.join(ROOT_DIR, "tools", "adb.exe")
elif OS_CHECK.startswith("linux"):
    SEP = "/"
    BUNDLED_ADB = os.path.join(ROOT_DIR, "tools", "adb")
elif OS_CHECK == "darwin":
    SEP = "/"
    BUNDLED_ADB = os.path.join(ROOT_DIR, "tools", "adb_mac")
else:
    raise RuntimeError("Unsupported operating system")

# Prefer ADB available in PATH.
ADB = shutil.which("adb")

# Windows official Platform Tools fallback.
if not ADB and OS_CHECK.startswith("win"):
    official_adb = r"C:\platform-tools\adb.exe"
    if os.path.isfile(official_adb):
        ADB = official_adb

# Fall back to bundled ADB.
if not ADB and os.path.isfile(BUNDLED_ADB):
    ADB = BUNDLED_ADB

if not ADB:
    raise FileNotFoundError("ADB executable not found")

if not OS_CHECK.startswith("win"):
    if not os.access(ADB, os.X_OK):
        os.chmod(ADB, 0o755)

# Start ADB server without automatically requesting root.
try:
    subprocess.run(
        [ADB, "start-server"],
        check=True,
        capture_output=True,
        text=True,
        timeout=20
    )
except (subprocess.CalledProcessError,
        subprocess.TimeoutExpired,
        OSError) as exc:
    raise RuntimeError(f"Unable to start ADB: {exc}") from exc

# Check Android shell permissions.
PERM = "shell"
SUC = ""

try:
    result = subprocess.run(
        [ADB, "shell", "id"],
        capture_output=True,
        text=True,
        timeout=15
    )

    if result.returncode == 0 and "uid=0" in result.stdout:
        PERM = "root"
    else:
        su_result = subprocess.run(
            [ADB, "shell", "su", "-c", "id"],
            capture_output=True,
            text=True,
            timeout=15
        )

        if su_result.returncode == 0 and "uid=0" in su_result.stdout:
            PERM = "root(su)"
            SUC = "su -c"

except (subprocess.TimeoutExpired, OSError) as exc:
    print(f"Permission check warning: {exc}")

print("Shell permissions: " + PERM)
REPORT.append(["Shell permissions", PERM])
