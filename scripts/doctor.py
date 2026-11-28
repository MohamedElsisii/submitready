#!/usr/bin/env python3
"""SubmitReady first-run check: is this Python ready, and if not, the exact fix.

    python scripts/doctor.py          # prints OK, or what is missing and the command that fixes it

It only reads: it never installs anything. Exit code 0 when ready, 1 when something needs fixing.
"""
from __future__ import annotations

import importlib
import sys

PACKAGES = [  # (import name, pip name, what it is for)
    ("docx", "python-docx", "reading and writing Word files"),
    ("lxml", "lxml", "reading Word and journal XML"),
    ("citeproc", "citeproc-py", "reference styles"),
    ("requests", "requests", "Crossref, PubMed and journal pages"),
    ("yaml", "pyyaml", "journal profiles"),
    ("PIL", "pillow", "figure files"),
    ("openpyxl", "openpyxl", "the Scopus journal list"),
]


def check() -> list[str]:
    problems = []
    if sys.version_info < (3, 10):
        problems.append(f"Python {sys.version.split()[0]} is too old: SubmitReady needs Python 3.10 or newer.")
    missing = []
    for mod, pip_name, why in PACKAGES:
        try:
            importlib.import_module(mod)
        except ImportError as e:
            if mod == "PIL" and ("undefined symbol" in str(e) or "DLL load failed" in str(e)):
                problems.append("Pillow is installed but cannot load its image libraries (common in conda base). Fix:\n"
                                f'  "{sys.executable}" -m pip install --force-reinstall --no-deps "pillow>=10"')
            else:
                missing.append((pip_name, why))
        except Exception as e:  # a package that is present but broken
            problems.append(f"{pip_name} is installed but fails to load ({type(e).__name__}: {e}). Reinstall it:\n"
                            f'  "{sys.executable}" -m pip install --force-reinstall {pip_name}')
    if not missing:
        try:
            from PIL import Image  # the import that fails when Pillow's own libraries are broken
            Image.new("RGB", (2, 2)).tobytes()
        except Exception as e:
            problems.append(f"Pillow cannot open images ({type(e).__name__}). Fix:\n"
                            f'  "{sys.executable}" -m pip install --force-reinstall --no-deps "pillow>=10"')
    if missing:
        names = " ".join(p for p, _ in missing)
        problems.append("Missing packages: " + ", ".join(f"{p} ({w})" for p, w in missing) + ". Install them with:\n"
                        f'  "{sys.executable}" -m pip install {names}')
    return problems


def main() -> int:
    problems = check()
    print(f"Python: {sys.executable} ({sys.version.split()[0]})")
    if not problems:
        print("OK: SubmitReady is ready to run.")
        return 0
    for p in problems:
        print("- " + p)
    print("Nothing was installed. Run the command above, then check again.")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
