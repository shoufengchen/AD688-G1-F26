# Step 36 ? VS Code Run All environment repair

The observed failure was `ModuleNotFoundError: No module named 'pyarrow'` in the employer research notebook. VS Code's Jupyter log showed that the selected interpreter was the system `/usr/bin/python3`, not the course virtual environment. The EC2 working repository was also 68 commits behind origin/main even though copies of the current notebooks had been placed there.

## Repair

- Backed up overlapping untracked files before a fast-forward merge, preserving the three restricted data/interim panels. Moved remaining duplicate old-layout notebook/script files to the private backup; retained unrelated local-only diagnostic files.
- Linked a workspace-local .venv to the existing verified M03 virtual environment (the environment is not committed).
- Verified imports of PyArrow, Spark, pandas, matplotlib, Jupyter and IPython in that interpreter.
- Updated the workspace interpreter and Jupyter working directory settings and set the local notebook kernel hints to the course environment.
- Selected the M03 kernel directly in the open VS Code notebook and ran the employer research notebook. The previously failing import cell completed successfully.
- Confirmed the data preparation notebook started with the same course kernel and progressed through its Spark/source-filtering steps.
- Added a separate notebook requirements manifest; the lightweight website requirements are unchanged.

Notebook 05 remains pending actual self-assessment input. The prior Step 35 EC2 execution receipt remains the evidence for the six-notebook full pipeline and nine identical output hashes; the live VS Code rerun is checked separately. No research sample, scoring method or data privacy policy was changed by the environment repair.

## Reproduction

Use the course environment as .venv and select its Jupyter kernel. Do not install packages globally into the system Python. If a notebook has cached an outdated kernel, select the proper kernel in VS Code and restart before Run All. The notebook manifest documents the verified runtime; the static Pages workflow does not execute the raw-source notebooks.
