"""The first-run check reports problems with their fix, and installs nothing."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import doctor  # noqa: E402


def test_ready_here():
    assert doctor.check() == []


def test_missing_and_broken_packages_give_the_fix(monkeypatch):
    real = __import__("importlib").import_module

    def fake(name, *a, **k):
        if name == "yaml":
            raise ImportError("No module named 'yaml'")
        if name == "PIL":
            raise ImportError("libtiff.so.6: undefined symbol: jpeg12_write_raw_data")
        return real(name, *a, **k)

    monkeypatch.setattr(doctor.importlib, "import_module", fake)
    out = "\n".join(doctor.check())
    assert "pip install pyyaml" in out and "journal profiles" in out
    assert "--force-reinstall --no-deps" in out and "conda base" in out
