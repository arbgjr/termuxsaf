"""Manual Samsung USB check. Never consume saved grants or caller-supplied URIs."""

import json
import os
import re
import shutil
import subprocess
import unittest
from uuid import uuid4

COMMANDS = ("managedir", "create", "stat", "write", "read", "rm")
# Narrow picker policy for the Samsung fixture, not a general URI resolver.
TREE = re.compile(
    rb"content://com\.android\.externalstorage\.documents/tree/"
    rb"[0-9A-Fa-f]{4}-[0-9A-Fa-f]{4}%3[Aa]TermuxSAF-Test"
)


def native(action, *args, data=b""):
    try:
        result = subprocess.run(
            ["termux-saf-" + action, *args], input=data, capture_output=True,
            timeout=120 if action == "managedir" else 45,
        )
    except (OSError, subprocess.TimeoutExpired):
        raise AssertionError(f"{action} unavailable or timed out") from None
    if result.returncode or result.stderr:
        raise AssertionError(f"{action} failed or produced diagnostics")
    return result.stdout


def check_usb():
    if os.environ.get("TERMUXSAF_TEST_USB") != "PO-DEDICATED":
        raise unittest.SkipTest("USB test requires explicit PO opt-in")
    if not os.path.isfile("/system/bin/getprop"):
        raise unittest.SkipTest("Android device unavailable")
    for action in COMMANDS:
        if not shutil.which("termux-saf-" + action):
            raise AssertionError(f"Missing termux-saf-{action}")

    tree = native("managedir").rstrip(b"\r\n")
    if not tree:
        raise unittest.SkipTest("No USB directory selected")
    if not TREE.fullmatch(tree):
        raise AssertionError("Select the dedicated USB test directory only")

    name = f"termuxsaf-{uuid4().hex}.bin"
    uri = native("create", "-t", "application/octet-stream", tree, name).rstrip(b"\r\n")
    if not re.fullmatch(re.escape(tree) + rb"/document/[A-Za-z0-9._%~-]+", uri):
        raise AssertionError("Unexpected creation URI, manual inspection required")
    try:
        info = json.loads(native("stat", uri))
    except (ValueError, RecursionError):
        raise AssertionError("Invalid file metadata") from None
    if (not isinstance(info, dict) or info.get("name") != name
            or info.get("type") != "application/octet-stream"
            or info.get("length") != 0 or info.get("uri") != uri.decode("ascii")):
        raise AssertionError("Cannot confirm new file ownership, inspect manually")

    try:
        for payload in (bytes(range(256)) * 4096, b"short\x00\xff"):
            native("write", uri, data=payload)
            if native("read", uri) != payload:
                raise AssertionError("Binary readback or truncation mismatch")
    finally:
        native("rm", uri)


class SamsungUSB(unittest.TestCase):
    def test_round_trip(self):
        check_usb()
