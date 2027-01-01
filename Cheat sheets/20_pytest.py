"""
TOPIC: pytest
WHAT:  Test framework
USE:   Automated tests
RUN:   pip install pytest, then: pytest 20_pytest.py -v

pytest finds test_*.py files and test_ functions by itself; this file's name
doesn't match, so pass it.
A plain assert is enough: on failure pytest shows both values.
"""
import pytest

def add(a, b):
    return a + b

# === 1. BASIC TEST (name starts with test_) ===
# One test checks one behavior.
def test_add():
    assert add(1, 2) == 3

# === 2. EXPECTED ERRORS ===
# Negative testing: the test passes only if the error happens.
def test_error():
    with pytest.raises(TypeError):
        add(1, "a")

# === 3. PARAMETRIZE: one test, many inputs ===
# Data-driven testing; each set of inputs is reported separately.
@pytest.mark.parametrize("a, b, total", [(1, 1, 2), (2, 3, 5)])
def test_many(a, b, total):
    assert add(a, b) == total

# === 4. FIXTURES: setup and teardown ===
# Prepare what tests need (user, browser, data) and clean up after yield.
@pytest.fixture
def user():
    data = {"name": "Sam"}   # setup
    yield data
    data.clear()             # teardown

def test_user(user):
    assert user["name"] == "Sam"

# === 5. BUILT-IN FIXTURES ===
# tmp_path: temporary folder. monkeypatch: temporary changes. capsys: captured
# prints.
def test_tmp(tmp_path):
    (tmp_path / "a.txt").write_text("x")

def test_env(monkeypatch):
    monkeypatch.setenv("MODE", "test")

def test_output(capsys):
    print("hi")
    assert capsys.readouterr().out == "hi\n"

# === 6. MARKS AND APPROX ===
# skip: don't run. xfail: known bug. approx: compare floats safely.
@pytest.mark.skip(reason="not ready")
def test_later():
    pass

@pytest.mark.xfail
def test_known_bug():
    assert False

def test_float():
    assert 0.1 + 0.2 == pytest.approx(0.3)

# === 7. COMMANDS ===
# Run only what you need while debugging.
# pytest -k add     run by name
# pytest -x         stop at first failure
# pytest -s         show print output

# === 8. GOTCHAS ===
# Shared fixtures go in conftest.py, no import needed
