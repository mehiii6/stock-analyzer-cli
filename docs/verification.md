# Project Verification

Run the following checks before merging changes:

- python -m pytest -v
- ruff check .
- ruff format --check .
- bash -n setup.sh
