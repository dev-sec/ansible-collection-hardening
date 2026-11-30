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

"""Property list conversion for macOS native policy commands."""

import plistlib


def macos_from_plist(value):
    return plistlib.loads(value.encode("utf-8"))


def macos_to_plist(value):
    return plistlib.dumps(value).decode("utf-8")


class FilterModule:
    def filters(self):
        return {
            "macos_from_plist": macos_from_plist,
            "macos_to_plist": macos_to_plist,
        }
