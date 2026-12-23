"""The package exposes a plain x.y.z version."""
import re
import unittest

import pyeitaa


class VersionTest(unittest.TestCase):
    def test_format(self):
        self.assertRegex(pyeitaa.__version__, re.compile(r"^\d+\.\d+\.\d+$"))


if __name__ == "__main__":
    unittest.main()
