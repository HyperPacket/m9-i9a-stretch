import os
import sys
import subprocess
import pytest

# Add parent directory to sys.path so we can import query
sys.path.insert(0, os.path.abspath(os.path.dirname(os.path.dirname(__file__))))

from query import execute_intent, INTENTS

def test_unknown_intent_exits_nonzero():
    stretch_dir = os.path.dirname(os.path.dirname(__file__))
    result = subprocess.run(
        [sys.executable, "query.py", "invalid intent"],
        capture_output=True,
        text=True,
        cwd=stretch_dir
    )
    assert result.returncode != 0
    assert "Unknown intent" in result.stderr
    assert "Supported intents are:" in result.stderr

def test_select_intent():
    res = execute_intent("list authors at NeurIPS")
    assert res.type == "SELECT"
    assert len(res) > 0

def test_select_vars_intent():
    res = execute_intent("papers per topic")
    assert res.type == "SELECT"
    assert len(res) > 0

def test_ask_intent():
    res = execute_intent("any prolific authors")
    assert res.type == "ASK"
    assert isinstance(res.askAnswer, bool)

def test_construct_intent():
    res = execute_intent("graph of 2023 papers")
    assert res.type == "CONSTRUCT"
    assert len(res) > 0
