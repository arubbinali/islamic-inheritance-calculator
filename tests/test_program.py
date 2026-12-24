"""Runs the real program with typed answers and checks what it prints."""
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# husband, wives, father, mother, daughters, sons, brothers, sisters,
# paternal grandfather, paternal grandmother, maternal grandmother,
# grandsons, granddaughters, wealth, zakat, mehr, loan, will
FAMILY = [0, 1, 1, 1, 2, 1, 0, 0, 0, 0, 0, 0, 0, 120000, 2000, 0, 5000, 10000]


def run(answers):
    env = {**os.environ, "MPLBACKEND": "Agg", "PYTHONIOENCODING": "utf-8", "APP_SMOKE_TEST": "1"}
    return subprocess.run([sys.executable, "launcher.py"], cwd=ROOT, env=env, encoding="utf-8",
                          input="\n".join(map(str, answers)) + "\n", capture_output=True, timeout=120)


def test_family_with_children():
    result = run(FAMILY)
    assert result.returncode == 0, result.stderr
    for text in ("1/8", "1/6", "Prescribed share"):
        assert text in result.stdout
