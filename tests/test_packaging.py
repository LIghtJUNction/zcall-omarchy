"""Prevent the AUR recipe from requiring the Omarchy desktop distribution."""
from pathlib import Path
import re
import shlex
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Packaging(unittest.TestCase):
    def test_arch_dependencies_are_resolvable_without_omarchy(self):
        recipe = (ROOT / "packaging/PKGBUILD.in").read_text()
        info = (ROOT / "packaging/SRCINFO.in").read_text()
        expected = ["python>=3.11", "gum", "zcalld>=0.2.0"]
        dependencies = re.search(r"^depends=\(([^\n]*)\)$", recipe, re.M)
        self.assertIsNotNone(dependencies)
        self.assertEqual(shlex.split(dependencies.group(1)), expected)
        self.assertEqual(re.findall(r"^\s*depends = (.+)$", info, re.M), expected)
        self.assertNotRegex(recipe, r"['\"]omarchy(?:[<>=]|['\"])")
        self.assertNotRegex(info, r"(?m)^\s*(?:opt|make|check)?depends = omarchy(?:[<>=:]|$)")
