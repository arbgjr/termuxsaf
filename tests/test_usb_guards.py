"""Synthetic tests only. Never start a Termux process."""

import json
import unittest
from unittest.mock import Mock, patch

import test_saf_usb as usb

TREE = b"content://com.android.externalstorage.documents/tree/ABCD-1234%3ATermuxSAF-Test"
FILE = TREE + b"/document/synthetic"


class USBGuards(unittest.TestCase):
    def setUp(self):
        self.env = self.enterContext(patch.dict(usb.os.environ, {}, clear=True))
        self.device = self.enterContext(patch("test_saf_usb.os.path.isfile", return_value=True))
        self.enterContext(patch("test_saf_usb.shutil.which", return_value="mock"))
        self.run = self.enterContext(patch("test_saf_usb.subprocess.run"))
        self.run.side_effect = self.respond
        self.env["TERMUXSAF_TEST_USB"] = "PO-DEDICATED"
        self.tree = TREE
        self.actions = []
        self.content = b""
        self.fail_at = None

    def respond(self, argv, *, input, capture_output, timeout):
        action = argv[0].removeprefix("termux-saf-")
        self.actions.append(action)
        if action == self.fail_at:
            return Mock(returncode=1, stderr=b"private diagnostic", stdout=b"")
        output = b""
        if action == "managedir":
            output = self.tree
        elif action == "create":
            self.assertEqual(argv[-2], TREE)
            self.name = argv[-1]
            output = FILE
        else:
            self.assertEqual(argv[1:], [FILE])
            if action == "stat":
                output = json.dumps(dict(name=self.name, uri=FILE.decode(),
                                         length=0, type="application/octet-stream")).encode()
            elif action == "write":
                self.content = input
            elif action == "read":
                output = self.content
        return Mock(returncode=0, stderr=b"", stdout=output)

    def test_no_opt_in(self):
        self.env.clear()
        with self.assertRaises(unittest.SkipTest):
            usb.check_usb()
        self.run.assert_not_called()

    def test_no_android(self):
        self.device.return_value = False
        with self.assertRaises(unittest.SkipTest):
            usb.check_usb()
        self.run.assert_not_called()

    def test_cancelled_picker(self):
        self.tree = b""
        with self.assertRaises(unittest.SkipTest):
            usb.check_usb()
        self.assertEqual(self.actions, ["managedir"])

    def test_wrong_tree(self):
        self.tree = TREE + b"-other"
        with self.assertRaises(AssertionError):
            usb.check_usb()
        self.assertEqual(self.actions, ["managedir"])

    def test_unverified_file_is_untouched(self):
        self.fail_at = "stat"
        with self.assertRaisesRegex(AssertionError, "^stat failed or produced diagnostics$"):
            usb.check_usb()
        self.assertEqual(self.actions, ["managedir", "create", "stat"])

    def test_write_failure_cleans_up_without_retry(self):
        self.fail_at = "write"
        with self.assertRaisesRegex(AssertionError, "write failed"):
            usb.check_usb()
        self.assertEqual(self.actions, ["managedir", "create", "stat", "write", "rm"])

    def test_round_trip(self):
        usb.check_usb()
        self.assertEqual(self.actions, ["managedir", "create", "stat", "write",
                                        "read", "write", "read", "rm"])
        self.assertEqual(len(self.run.call_args_list[3].kwargs["input"]), 2**20)
        self.assertEqual(self.content, b"short\x00\xff")
