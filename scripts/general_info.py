
"""
Collect basic, non-sensitive Android device information.
Compatible with Windows, Linux and macOS ADB installations.
"""

import time
import subprocess

from scripts.report import REPORT
from scripts.os_check import ADB


print("\nGeneral Device Information\n")


# --------------------------------------------------
# ADB command helper
# --------------------------------------------------

def run_adb_command(arguments):
    """Execute an ADB command and return its standard output."""

    try:
        result = subprocess.run(
            [ADB] + arguments,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15
        )

        if result.returncode != 0:
            return ""

        return result.stdout.strip()

    except (subprocess.TimeoutExpired, OSError) as error:
        print("ADB command error:", error)
        return ""


# --------------------------------------------------
# Check connected Android device
# --------------------------------------------------

DEVICE_STATE = run_adb_command(["get-state"])

if DEVICE_STATE != "device":
    raise RuntimeError(
        "No authorized Android device found. "
        "Check USB debugging and ADB connection."
    )


# --------------------------------------------------
# Device serial number
# --------------------------------------------------

ADB_SN = run_adb_command(["get-serialno"])

if not ADB_SN:
    ADB_SN = "Unknown"

print(" ADB serial:", ADB_SN)
REPORT.append(["ADB serial", ADB_SN])


# --------------------------------------------------
# Android system properties
# --------------------------------------------------

def get_device_property(property_name):
    """Retrieve a property using Android getprop."""

    value = run_adb_command(
        ["shell", "getprop", property_name]
    )

    return value if value else "Unknown"


# Manufacturer
DEVICE_MANUF = get_device_property(
    "ro.product.manufacturer"
)

# Model
DEVICE_MODEL = get_device_property(
    "ro.product.model"
)

# Brand
DEVICE_BRAND = get_device_property(
    "ro.product.brand"
)

# Device codename
DEVICE_NAME = get_device_property(
    "ro.product.device"
)

# Android version
ANDROID_VER = get_device_property(
    "ro.build.version.release"
)

# Android SDK version
ANDROID_SDK = get_device_property(
    "ro.build.version.sdk"
)

# Build ID
BUILD_ID = get_device_property(
    "ro.build.display.id"
)


# --------------------------------------------------
# Display device information
# --------------------------------------------------

print(" Manufacturer:", DEVICE_MANUF)
print(" Device model:", DEVICE_MODEL)
print(" Brand:", DEVICE_BRAND)
print(" Device name:", DEVICE_NAME)
print(" Android version:", ANDROID_VER)
print(" Android SDK:", ANDROID_SDK)
print(" Build number:", BUILD_ID)


# --------------------------------------------------
# Add information to report
# --------------------------------------------------

REPORT.append(["Manufacturer", DEVICE_MANUF])
REPORT.append(["Model", DEVICE_MODEL])
REPORT.append(["Brand", DEVICE_BRAND])
REPORT.append(["Device name", DEVICE_NAME])
REPORT.append(["Android version", ANDROID_VER])
REPORT.append(["Android SDK", ANDROID_SDK])
REPORT.append(["Build name", BUILD_ID])


# --------------------------------------------------
# Local and Android device time
# --------------------------------------------------

LOCAL_TIME = time.strftime(
    "%Y-%m-%d %H:%M:%S %Z"
)

ANDROID_TIME = run_adb_command(
    ["shell", "date", "+%F %T %Z"]
)

print(" Local time:", LOCAL_TIME)
print(" Android time:", ANDROID_TIME or "Unavailable")

REPORT.append(["Local time", LOCAL_TIME])
REPORT.append([
    "Android time",
    ANDROID_TIME or "Unavailable"
])


print("\nBasic device information collected successfully.")
