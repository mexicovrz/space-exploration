#!/usr/bin/env python3
"""Make Buildozer 1.6.0 install a stable Android build-tools package.

sdkmanager lists ``build-tools;38.0.0-rc1``. Buildozer turns that id into
``38.0.0rc1`` via ``packaging.version`` and asks for a package that does not
exist, so a fresh SDK never gets ``aidl``. Prefer the newest stable release
instead. Same change as https://github.com/kivy/buildozer/pull/2068.
"""

import sys
from pathlib import Path

OLD_READ = "        return max(versions)\n"
NEW_READ = """\
        # Prefer stable versions: a pre-release folder (e.g. "38.0.0-rc1")
        # does not match its normalized version string (38.0.0rc1).
        stable_versions = [v for v in versions if not v.is_prerelease]
        return max(stable_versions or versions)
"""

OLD_INSTALL = "        latest_v_build_tools = sorted(available_v_build_tools)[-1]\n"
NEW_INSTALL = """\
        # Prefer stable build tools: a pre-release such as
        # "build-tools;38.0.0-rc1" is normalized by packaging to 38.0.0rc1,
        # which is not a valid sdkmanager package id.
        stable_v_build_tools = [
            v for v in available_v_build_tools if not v.is_prerelease]
        latest_v_build_tools = sorted(
            stable_v_build_tools or available_v_build_tools)[-1]
"""


def patch_text(text):
    if "stable_v_build_tools" in text and "stable_versions" in text:
        return text, False
    if OLD_READ not in text or OLD_INSTALL not in text:
        raise SystemExit(
            "unexpected buildozer android.py; cannot apply the build-tools patch"
        )
    text = text.replace(OLD_READ, NEW_READ, 1)
    text = text.replace(OLD_INSTALL, NEW_INSTALL, 1)
    return text, True


def android_py_path():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    import buildozer.targets.android as android

    return Path(android.__file__)


def main():
    path = android_py_path()
    text, changed = patch_text(path.read_text())
    if changed:
        path.write_text(text)
        print(f"patched {path}")
    else:
        print(f"already patched: {path}")


if __name__ == "__main__":
    main()
