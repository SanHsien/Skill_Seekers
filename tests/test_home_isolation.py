"""The test run must never write into the developer's real home directory."""

import os
import tempfile
from pathlib import Path


def test_home_is_a_throwaway_directory():
    home = Path.home().resolve()
    assert home.name.startswith("skill-seekers-test-home-")
    assert home.parent == Path(tempfile.gettempdir()).resolve()


def test_application_folders_are_inside_the_throwaway_home():
    home = Path.home().resolve()
    for name in ("APPDATA", "LOCALAPPDATA", "XDG_CONFIG_HOME", "XDG_DATA_HOME"):
        assert home in Path(os.environ[name]).resolve().parents
