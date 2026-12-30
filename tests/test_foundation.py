import importlib
import io
import sys
import tomllib
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class FoundationTests(unittest.TestCase):
    def test_package_metadata(self):
        with (ROOT / "pyproject.toml").open("rb") as source:
            project = tomllib.load(source)["project"]
        self.assertEqual(project["name"], "termuxsaf")
        self.assertEqual(project["dependencies"], [])
        self.assertEqual(project["license"], "MIT")
        self.assertEqual(project["requires-python"], ">=3.11")

    def test_import_without_termux_or_interaction(self):
        output = io.StringIO()
        with (
            patch.dict(sys.modules),
            patch.dict("os.environ", {"PATH": ""}, clear=True),
            patch("subprocess.Popen") as launch,
            patch("builtins.input", side_effect=AssertionError) as prompt,
            patch("socket.socket") as network,
            redirect_stdout(output),
            redirect_stderr(output),
        ):
            sys.modules.pop("termuxsaf", None)
            package = importlib.import_module("termuxsaf")
            self.assertEqual(Path(package.__file__).resolve(),
                             ROOT / "src/termuxsaf/__init__.py")
            launch.assert_not_called()
            prompt.assert_not_called()
            network.assert_not_called()
        self.assertEqual(output.getvalue(), "")

    @unittest.skip("Requires a real device, fresh PO opt-in and future SAF backend")
    def test_external_storage_integration(self):
        self.fail("Integration is outside issue #1")
