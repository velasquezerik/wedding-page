# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Django 4.2 wedding website (photo gallery plus per-guest RSVP invitations) on Python 3.12, with Celery and Redis scaffolding. Live at https://heyzelortega.erikvelasquez.com/ (see `docs/deployment.md`; production may not match this repo).

## Git

Never run `git` or `gh` commands. Show Git commands only when the user asks for them, as a full pull request flow. Record each completed task in `docs/changelog.md`. Details are in `.claude/rules/no-git.md`; `.claude/settings.json` also denies these commands.

## Documentation

Documentation goes in `docs/`; `README.md` is the only guide at the root. Tasks are listed in `docs/roadmap.md`.

## Commands

```bash
pipenv install --dev
pipenv run server          # runserver
pipenv run migrate
pipenv run makemigrations
pipenv run static          # collectstatic
pipenv run tests           # pytest
pipenv run pytest apps/misc/tests.py::test_parse_int   # single test
pipenv run flake8          # max line length 120
pipenv run isort .
pipenv run celery          # worker with autoreload; needs Redis

docker-compose up          # web (:8000, http), worker, redis
docker-compose run --rm web python manage.py migrate
```

- Without a `.env`, settings default to `ENV=prod`, `DEBUG=off` and SQLite (`db.sqlite3`). Set `ENV=dev` and `DEBUG=on` for local work; `README.md` has a sample `.env`; all variables are in `docs/configuration.md`.
- Docker Compose requires both `.env` and `.env.docker` (the latter overrides `DATABASE_URL` to reach Postgres on the host).
- The default broker is `redis://cache`, the Compose alias. Outside Docker, set `CELERY_BROKER_URL`.
- Dependencies are declared in `Pipfile` / `Pipfile.lock`, which the Dockerfile installs from. `Requirements.txt` is a separate hand-kept pin list.

## Architecture

`conf/` is the project (settings, root URLs, Celery app). All settings come from environment variables through `django-environ` in the single `conf/settings.py`. Apps live under `apps/` and are referenced as `apps.<name>`.

- **`apps.home`** (mounted at `/`): paginated photo gallery (`templates/home/index2.html`), download, videos (`/videos/`) and bulk upload of both (staff only). `Photo.image_resize` is an imagekit derivative generated from the original.
- **`apps.invitation`** (mounted at `/invitation/`): each guest or party gets an `Invitation` whose UUID URL is its only access control. Guests have no logins. Records are created through Django admin. The `confirm` and `notComing` views write `status`, `not_coming` and `n_people_confirm`, which the single template `templates/invitation/index.html` reads; `civil` toggles the civil ceremony section. This app's views also serve the project's 404 and 500 pages. UI text is in Spanish.
- **`apps.misc`**: only a dummy Celery task and management commands. No product feature currently uses Celery.

Templates are all in the top-level `templates/`, not inside the apps.

**Static files:** edit sources in `apps/<app>/static/<app>/`. The top-level `static/` is committed `collectstatic` output (`STATIC_ROOT`), so don't edit it by hand; it can lag behind the sources.

**Media:** local `media/` by default. `USE_STORAGE=on` moves both media and static files to Google Cloud Storage, using `GS_BUCKET_NAME` and a `gcpCredential.json` in the working directory.

## Known pitfalls

- `pytest.ini` takes precedence, so the `[tool:pytest]` section in `setup.cfg` (including `CELERY_TASK_ALWAYS_EAGER=on` and the test env vars) is ignored.
- `pipenv run test-celery` calls a nonexistent `command_test_celery`; use `python manage.py test_celery`.
- `USE_SENTRY=on` fails unless `sentry-sdk` is added to the dependencies.
- Compose has no nginx service; `nginx/default.conf` is unused.
