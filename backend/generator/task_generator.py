
from pathlib import Path
from datetime import datetime, timezone
from uuid import uuid4


def generate_tasks(repository_analysis: dict, limit: int = 5) -> list:
    """
    Generate structured coding-task ideas from repository analysis.

    This is a rule-based MVP, not an AI-generated task system.
    """

    if not isinstance(repository_analysis, dict):
        raise ValueError("Repository analysis must be a dictionary")

    repository = repository_analysis.get("repository")

    if not repository:
        raise ValueError("Repository name is missing")

    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 1 or limit > 20:
        raise ValueError("Limit must be an integer between 1 and 20")

    python_files = repository_analysis.get("python_files", [])
    test_files = repository_analysis.get("test_files", [])
    functions = repository_analysis.get("functions", [])
    classes = repository_analysis.get("classes", [])

    if not all(isinstance(items, list) for items in
               [python_files, test_files, functions, classes]):
        raise ValueError("Repository analysis lists have an invalid format")

    tasks = []

    if functions:
        tasks.append({
            "title": "Improve an existing function",
            "description": (
                f"Select a suitable function from the {repository} repository "
                "and propose a safe, testable improvement."
            ),
            "requirements": [
                "Identify the selected function and its current behavior.",
                "Define the expected improved behavior.",
                "Preserve existing public behavior unless explicitly changed.",
                "Add tests for normal and edge cases."
            ],
            "difficulty": "medium",
            "source": functions[0],
            "category": "function improvement"
        })

    if classes:
        tasks.append({
            "title": "Improve an existing class",
            "description": (
                f"Identify a class in {repository} and propose a "
                "backward-compatible improvement."
            ),
            "requirements": [
                "Identify the class and its responsibilities.",
                "Describe the proposed improvement.",
                "Preserve existing interfaces where possible.",
                "Add tests for the changed behavior."
            ],
            "difficulty": "medium",
            "source": classes[0],
            "category": "class improvement"
        })

    if test_files:
        tasks.append({
            "title": "Improve test coverage",
            "description": (
                f"Review an existing test file in {repository} and "
                "identify missing test scenarios."
            ),
            "requirements": [
                "Select an existing test file.",
                "Identify an untested behavior or edge case.",
                "Write a test for the missing scenario.",
                "Verify the test passes."
            ],
            "difficulty": "easy",
            "source": test_files[0],
            "category": "testing"
        })

    if python_files:
        tasks.append({
            "title": "Improve Python module documentation",
            "description": (
                f"Improve documentation for a Python module in {repository}."
            ),
            "requirements": [
                "Select a Python module.",
                "Identify unclear or missing documentation.",
                "Add accurate documentation.",
                "Check that documented behavior matches the implementation."
            ],
            "difficulty": "easy",
            "source": python_files[0],
            "category": "documentation"
        })

    tasks.append({
        "title": "Create a regression test",
        "description": (
            f"Create a regression test for a verified behavior in {repository}."
        ),
        "requirements": [
            "Identify a behavior that must remain stable.",
            "Write a test that reproduces the expected behavior.",
            "Run the relevant test suite.",
            "Confirm existing tests continue to pass."
        ],
        "difficulty": "medium",
        "source": None,
        "category": "regression testing"
    })

    selected_tasks = tasks[:limit]

    for task in selected_tasks:
        task["task_id"] = f"CF-{uuid4().hex[:8].upper()}"
        task["repository"] = repository
        task["created_at"] = datetime.now(timezone.utc).isoformat()
        task["status"] = "draft"

    return selected_tasks
