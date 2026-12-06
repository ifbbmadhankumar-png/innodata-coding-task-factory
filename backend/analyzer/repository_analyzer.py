
import ast
from pathlib import Path


def analyze_repository(repository_path: str) -> dict:
    root = Path(repository_path).resolve()

    if not root.exists() or not root.is_dir():
        raise ValueError(f"Repository folder not found: {root}")

    ignored_dirs = {
        ".git", ".venv", "venv", "__pycache__",
        ".tox", ".pytest_cache", "build", "dist"
    }

    all_files = []
    python_files = []
    test_files = []
    functions = []
    classes = []
    parse_errors = []

    for file_path in root.rglob("*"):
        if not file_path.is_file():
            continue

        relative_path = file_path.relative_to(root)

        if any(part in ignored_dirs for part in relative_path.parts):
            continue

        all_files.append(relative_path.as_posix())

        if file_path.suffix != ".py":
            continue

        python_files.append(relative_path.as_posix())

        if (
            file_path.name.startswith("test_")
            or file_path.name.endswith("_test.py")
            or "tests" in relative_path.parts
        ):
            test_files.append(relative_path.as_posix())

        try:
            source = file_path.read_text(
                encoding="utf-8",
                errors="replace"
            )
            tree = ast.parse(source, filename=str(relative_path))

            for node in ast.walk(tree):
                if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    functions.append({
                        "name": node.name,
                        "file": relative_path.as_posix(),
                        "line": node.lineno
                    })

                elif isinstance(node, ast.ClassDef):
                    classes.append({
                        "name": node.name,
                        "file": relative_path.as_posix(),
                        "line": node.lineno
                    })

        except (SyntaxError, ValueError) as error:
            parse_errors.append({
                "file": relative_path.as_posix(),
                "error": str(error)
            })

    return {
        "repository": root.name,
        "repository_path": str(root),
        "total_files": len(all_files),
        "python_files_count": len(python_files),
        "test_files_count": len(test_files),
        "functions_count": len(functions),
        "classes_count": len(classes),
        "python_files": python_files,
        "test_files": test_files,
        "functions": functions,
        "classes": classes,
        "parse_errors": parse_errors
    }
