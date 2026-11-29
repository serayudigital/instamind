"""Shared helpers for the InstaMind test suite.

Every test runs the tools the way a skill runs them: as a subprocess, from
the repository root, with the same arguments a SKILL.md shows.
"""

import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "tools")


def run(tool, *args, expect_code=None):
    """Run a tool and return (returncode, stdout, stderr)."""
    cmd = [sys.executable, os.path.join(TOOLS, tool)] + [str(a) for a in args]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8",
                          errors="replace", cwd=ROOT)
    if expect_code is not None:
        assert proc.returncode == expect_code, (
            f"{tool} exited {proc.returncode}, expected {expect_code}\n"
            f"stdout: {proc.stdout}\nstderr: {proc.stderr}")
    return proc.returncode, proc.stdout, proc.stderr


def run_json(tool, *args, expect_code=None):
    """Run a tool with --json and parse the result."""
    code, out, err = run(tool, *args, "--json", expect_code=expect_code)
    try:
        return json.loads(out), code
    except json.JSONDecodeError:
        raise AssertionError(
            f"{tool} did not emit JSON.\nstdout: {out}\nstderr: {err}")


def write(tmp_path, name, text):
    """Write a fixture file and return its path."""
    path = os.path.join(str(tmp_path), name)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path
