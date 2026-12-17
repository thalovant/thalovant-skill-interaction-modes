"""Guard the installed skill's reviewed filelock dependency and lock behavior."""
import json
import tomllib
from importlib.metadata import distribution, requires, version
from pathlib import Path

import pytest
from filelock import FileLock, Timeout
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet
from packaging.version import Version

PACKAGE = "thalovant-skill-interaction-modes"
ROOT = Path(__file__).resolve().parents[1]
# filelock below 4.3.0 is inside published advisory ranges; 4.5.1 needs Python 3.11.
PATCHED = SpecifierSet(">=4.5.1,<5")
COMBO_URL = (
    "https://github.com/goldyfruit/combo-lock/archive/"
    "3aa5c729171ab161e54623c59ca8b41e3451c5f5.tar.gz"
    "#sha256=e653deca0dead17177ad141026881899889e8b5c0be5884ebef098d266dc70a7"
)


def _filelock_requirements(entries: list[str]) -> list[Requirement]:
    """Return the filelock requirements among requirement-file or metadata lines."""
    requirements = [Requirement(line) for line in entries
                    if line.strip() and not line.lstrip().startswith(("#", "-"))]
    return [item for item in requirements if item.name == "filelock"]


def _assert_patched(locks: list[Requirement]) -> None:
    """Every supported interpreter must install the same FileLock range."""
    assert locks == [Requirement("filelock>=4.5.1,<5")]


def test_installed_metadata_pins_reviewed_filelock() -> None:
    """The installed package must enforce both the interpreter and lock floors."""
    assert distribution(PACKAGE).metadata["Requires-Python"] == ">=3.11"
    _assert_patched(_filelock_requirements(requires(PACKAGE) or []))
    assert Version(version("filelock")) in PATCHED


def test_requirements_install_uses_same_pin() -> None:
    """The requirements install route must agree with package metadata."""
    lines = (ROOT / "requirements.txt").read_text().splitlines()
    _assert_patched(_filelock_requirements(lines))


def test_uv_and_pip_installs_use_the_reviewed_combo_lock() -> None:
    """Both install routes name the same combo-lock archive and hash for 3.11+."""
    project = tomllib.loads((ROOT / "pyproject.toml").read_text())
    overrides = sorted(str(Requirement(item)) for item in project["tool"]["uv"]["override-dependencies"])
    assert overrides == [str(Requirement(f"combo-lock @ {COMBO_URL}"))]
    ci = (ROOT / ".github/ci/runtime-security-requirements.txt").read_text().splitlines()
    pinned = sorted(str(Requirement(line)) for line in ci if line.strip() and not line.startswith("#"))
    assert pinned == sorted([
        str(Requirement(f'combo-lock @ {COMBO_URL}')),
        str(Requirement('filelock>=4.5.1,<5')),
        str(Requirement("certifi>=2026.10.19")),
    ])


def test_installed_combo_lock_is_the_reviewed_build() -> None:
    """CI must test against the combo-lock build hubs run, not the published one."""
    combo = distribution("combo-lock")
    assert combo.version == "0.3.1+thalovant.1"
    origin = json.loads(combo.read_text("direct_url.json") or "{}")
    assert origin.get("url") == COMBO_URL.split("#", 1)[0]


def test_classic_filelock_exclusion_and_reuse(tmp_path: Path) -> None:
    """The selected dependency still excludes a competing lock and can reopen."""
    path = str(tmp_path / "skill.lock")
    first, second = FileLock(path), FileLock(path)
    with first:
        with pytest.raises(Timeout):
            second.acquire(timeout=0)
    with second.acquire(timeout=0):
        assert second.is_locked
