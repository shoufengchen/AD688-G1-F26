# Classroom Step 09 — Initial requirements.txt

**Lecture sequence:** Immediately after rendering/publishing the first introduction page, the instructor creates `requirements.txt` and initially types `pandas`. Additional plotting dependencies are considered later in the deployment-error demonstration.

## Action

- Created root-level `requirements.txt` with `pandas>=2.2,<3.0` for the project's Python 3.12 environment.
- Did **not** add the entire future model/plotting stack prematurely. When a later code cell requires a package, it will be added as a separate evidence-backed step, then deployed/tested.
- Our present Quarto publishing workflow uses a **static render** and does not execute Python. Thus this dependency manifest documents the future Python-side requirements; it is not evidence that Python packages were installed in GitHub Actions.

**Acceptance:** file exists, dependency entry is syntactically recognized, Git commit and push are confirmed. Next teacher step: GitHub Pages source and deployment verification.
