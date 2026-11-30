# Copyright 2026 DevSec Hardening Framework Team, Joseph Erdosy
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Exercise the property list types used by authorizationdb and pwpolicy."""

import importlib.util
from pathlib import Path
import plistlib
import unittest


spec = importlib.util.spec_from_file_location(
    "macos_plist",
    Path(__file__).resolve().parents[2] / "roles/macos_hardening/filter_plugins/plist.py",
)
plist = importlib.util.module_from_spec(spec)
spec.loader.exec_module(plist)


class PlistTests(unittest.TestCase):
    def test_security_properties_retain_types_and_escaped_strings(self):
        policy = {"shared": False, "authenticate-user": True, "timeout": 900, "group": "admin", "comment": "<a & b>"}
        self.assertEqual(plist.macos_from_plist(plist.macos_to_plist(policy)), policy)

    def test_invalid_native_output_is_rejected(self):
        with self.assertRaises(plistlib.InvalidFileException):
            plist.macos_from_plist("authorizationdb read failed")


if __name__ == "__main__":
    unittest.main()
