# python profile

1. Use Python 3.12. Make a venv, activate it, and install with `python -m pip install -r requirements-dev.txt`.
2. Put importable packages in `src/` and tests in `tests/`. For a packaged app, add/install its actual dependency manifest too and add that install step to CI.
3. Run `make check`. Ruff checks formatting, lint and function complexity (16); pytest reports line coverage. No coverage floor yet.

Local tool output is the source of truth. Start with a useful baseline before adding a coverage floor.
