
from backend.analyzer.repository_analyzer import analyze_repository


def test_analyzer_counts_python_files(tmp_path):
    (tmp_path / "example.py").write_text(
        "def hello():\n    return 'Hello'\n",
        encoding="utf-8",
    )

    result = analyze_repository(str(tmp_path))

    assert result["total_files"] == 1
    assert result["python_files_count"] == 1
    assert result["functions_count"] == 1
    assert result["parse_errors"] == []


def test_analyzer_detects_test_files(tmp_path):
    tests_dir = tmp_path / "tests"
    tests_dir.mkdir()

    (tests_dir / "test_example.py").write_text(
        "def test_hello():\n    assert True\n",
        encoding="utf-8",
    )

    result = analyze_repository(str(tmp_path))

    assert result["test_files_count"] == 1


def test_analyzer_rejects_missing_repository(tmp_path):
    missing_path = tmp_path / "missing"

    try:
        analyze_repository(str(missing_path))
        assert False, "Expected ValueError"
    except ValueError:
        pass
