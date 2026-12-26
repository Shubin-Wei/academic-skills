"""python_check.py: import first in a script; on Python older than 3.11 it stops and prints how to run the script."""
import shutil
import sys

MIN_PYTHON = (3, 11)
PACKAGES = "python-docx pymupdf matplotlib numpy pillow"


def advice():
    """Commands that give this machine a Python new enough for the scripts."""
    newer = next((p for v in range(20, 10, -1) for p in [shutil.which("python3.%d" % v)] if p), None)
    if not newer:
        return "install Python 3.11+ (uv, conda or pyenv), then: pip install " + PACKAGES
    venv = "~/.cache/academic-report/venv"
    return ("%s -m venv %s && %s/bin/pip install %s\n  then run the scripts with %s/bin/python"
            % (newer, venv, venv, PACKAGES, venv))


if sys.version_info < MIN_PYTHON and not sys.argv[0].endswith("doctor.py"):  # doctor.py reports it itself
    sys.exit("academic-report scripts need Python 3.11+; this is %s (%s)\n  %s"
             % (sys.version.split()[0], sys.executable, advice()))
