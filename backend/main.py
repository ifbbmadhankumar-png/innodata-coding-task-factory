
from pathlib import Path

from fastapi import FastAPI, HTTPException

from backend.analyzer.repository_analyzer import analyze_repository
from backend.generator.task_generator import generate_tasks

app = FastAPI(
    title="CodeForge AI",
    description="Automated Coding Task Factory",
    version="0.3.0",
)


@app.get("/")
def home():
    return {
        "project": "CodeForge AI",
        "message": "Welcome to CodeForge AI",
        "status": "running",
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "CodeForge AI",
    }


def get_click_path():
    project_root = Path(__file__).resolve().parent.parent
    return project_root / "repositories" / "click"


@app.get("/analyze/click")
def analyze_click():
    click_path = get_click_path()

    try:
        result = analyze_repository(str(click_path))

        return {
            "message": "Repository analysis completed",
            "repository": result["repository"],
            "total_files": result["total_files"],
            "python_files_count": result["python_files_count"],
            "test_files_count": result["test_files_count"],
            "functions_count": result["functions_count"],
            "classes_count": result["classes_count"],
            "parse_errors": result["parse_errors"],
        }

    except (ValueError, OSError) as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )


@app.get("/generate/click")
def generate_click_tasks(limit: int = 5):
    click_path = get_click_path()

    try:
        analysis = analyze_repository(str(click_path))
        tasks = generate_tasks(analysis, limit=limit)

        return {
            "message": "Coding task proposals generated successfully",
            "repository": analysis["repository"],
            "total_tasks": len(tasks),
            "tasks": tasks,
            "note": (
                "These are rule-based task proposals. "
                "They are not yet verified benchmark tasks."
            ),
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except OSError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error),
        )
