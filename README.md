<<<<<<< HEAD
# CodeForge AI – Automated Coding Task Factory

**Innodata AI Hackathon Project**

## Overview
CodeForge AI is a prototype that analyzes open-source Python repositories and generates structured coding task proposals. It combines static code analysis, rule-based generation, FastAPI, Docker, pytest, and Harbor.

## Core Features
- Python repository analysis using AST.
- Detection of functions, classes, and test files.
- Automated coding task proposal generation.
- FastAPI endpoints for analysis and generation.
- Harbor-compatible task packaging.
- Docker-based test execution.

## Technology Stack
Python, FastAPI, AST, Docker, pytest, Harbor v0.25.0, Git and GitHub.

## API Endpoints
- `/` – Application status
- `/health` – Health check
- `/docs` – API documentation
- `/analyze/click` – Analyze Click repository
- `/generate/click` – Generate coding task proposals

Start the backend:

```bash
python -m uvicorn backend.main:app --reload
```

## Verification Results
- Docker image: built successfully.
- Harbor lint: passed with zero findings.
- Harbor dry-run: passed for one trial.
- Automated tests: **2 passed**.

The full Harbor agent trial has not yet been completed.

## Example Harbor Task
`codeforge/click-improve-function`

This task tests whether configuration aliases are replaced when a new configuration is loaded and cleared when the aliases section is missing.

This is a deliberately defined enhancement exercise, not a claim of an upstream Click defect.

## Author
**Madhan Kumar**

GitHub: https://github.com/ifbbmadhankumar-png

## Project Status
The analyzer, rule-based generator, API, Harbor task scaffold, Docker environment, reference solution, and two automated tests are implemented. Frontend integration and full Harbor agent execution remain future work.
=======
# innodata-coding-task-factory
AI-powered Automated Coding Task Factory – Innodata AI Hackathon Project
>>>>>>> fbe22d8d304601c041b97f577165af9c841171d7
