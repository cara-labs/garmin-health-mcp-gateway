# Garmin Health Gateway

This is a standalone Python service and nested Git repository. Keep its commits and dependency changes scoped here; do not move it into the root package.

- Application: `src/`; tests: `tests/`; schema/migrations: `migrations/`.
- Compose/container deployment files and operational docs live beside the service.
- Install with `python -m pip install -e '.[dev]'`; validate with `python -m ruff check .` and `python -m pytest`.
- Protect Garmin credentials and health data; never commit local environment files or database dumps.
