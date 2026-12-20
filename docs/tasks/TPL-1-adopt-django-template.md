# TPL-1: Adapt the project to the Django starter template

**Status:** not started. **Priority:** P2.

Reference: `/Users/erik/work/templates/start-django-project`, the base for all of the owner's Django projects. The comparison below was made on 2026-12-20 by reading both projects; nothing was run. Check the template again before starting, as it may have changed.

## Goal

This project has the template's structure, tooling and conventions, and still does what it does today: the gallery, photo upload and download, and guest invitations with RSVP.

## Must not break

- **Invitation links.** Guests may already have them. Keep the `/invitation/<uuid>/` URLs and every `Invitation` ID.
- **Data.** Keep invitations, events, photos and the files in `media/`.

## Differences

| Area | This project | Template |
| --- | --- | --- |
| Python and Django | 3.12, 4.2 | 3.14, 6.1 |
| Dependencies | Pipenv, `Requirements.txt` | uv, `pyproject.toml`, `uv.lock` |
| Commands | Pipenv scripts | `Makefile` |
| Settings | `conf/settings.py` | `conf/settings/{base,local,development,test,production}.py` |
| Database driver | `psycopg2-binary` | `psycopg` 3, PostgreSQL 15 or newer |
| Users and admin | Django defaults | `apps.users` (email login), django-allauth, custom admin site |
| Email | `EMAIL_BACKEND` | `MAILERS` |
| Tests | `pytest.ini`, one placeholder | `pyproject.toml`, `tests/` |
| Generated files | `static/`, `db.sqlite3`, logs committed | Ignored |
| Documentation | `README.md` | Short `README.md`, guides in `docs/` |

## Steps

Do them in order, one pull request each where practical.

### 1. Protect the data

- [ ] Find out where the live data is (PostgreSQL or SQLite) and back it up, with `media/`.
- [ ] Export `home` and `invitation` data with `dumpdata`, and check that it loads into an empty database.

### 2. Tooling

- [ ] Add `pyproject.toml`, `.python-version` and `uv.lock`; remove `Pipfile`, `Pipfile.lock` and `Requirements.txt`.
- [ ] Add the template's `Makefile`, `setup.cfg`, `.editorconfig`, `.gitignore` and `.dockerignore`. Keep `gcpCredential.json` ignored.
- [ ] Drop `django-registration-redux` if nothing needs it. Keep `django-imagekit` and `pillow`, which the gallery uses.

### 3. Settings and upgrade

- [ ] Split the settings into `conf/settings/`, keeping `apps.home` and `apps.invitation`.
- [ ] Upgrade to Python 3.14 and Django 6.1, reading the release notes from 5.0 to 6.1 for removals.
- [ ] Replace `EMAIL_BACKEND` with `MAILERS`.
- [ ] Add `.env.example` and `.env.docker.example`.
- [ ] Set `SECRET_KEY` and `ALLOWED_HOSTS` wherever the site is deployed. Production settings require them and redirect to HTTPS.

### 4. Users and admin

The template uses a custom user model. Django cannot switch to one on a database that already has the default user tables, so this needs a **new database**.

- [ ] Copy `apps/users`, `conf/admin.py`, `conf/apps.py`, the allauth settings, middleware and URLs, and the account templates.
- [ ] Create a new database, migrate, load the data from step 1 and create a superuser. Existing admin accounts are not carried over.
- [ ] Open a few real invitation links and confirm an RSVP.

### 5. Code and templates

- [ ] Copy `apps/misc` from the template (`email.py`, fixed `celery_autoreload`, `test_celery`).
- [ ] Take the template's `conf/urls.py`, keeping the `home` and `invitation` routes and the custom error handlers.
- [ ] Keep the wedding pages' own design. Use the template's `base.html` for account pages, and keep this project's `404.html` and `500.html`.
- [ ] Keep `/upload/` limited to staff, and check the redirect works with the allauth admin login.
- [ ] Return status 404 and 500 from the error handlers, which return 200 today.

### 6. Docker and generated files

- [ ] Take the template's `Dockerfile`, `docker-compose.yml` and `nginx/default.conf`, with image names for this project.
- [ ] Stop committing `static/`, `db.sqlite3` and log files. Move any change that exists only in `static/` to the app's `static/` folder first (`home/css/gallery-clean.css` differs).
- [ ] Decide how production serves static and media files. The template does not solve this yet.

### 7. Tests

- [ ] Copy the template's `tests/` and adjust them for this project's home page.
- [ ] Add tests for the invitation views (confirm, not coming, unknown ID), upload and download.

### 8. Documentation

All documentation goes in `docs/`. `README.md` stays at the root as a short overview that links to it, as in the template.

- [ ] Update `README.md` and the guides in `docs/` to match the new setup.
- [ ] Update `CLAUDE.md`, keeping its Git rule and `docs/changelog.md`.

## Done when

- [ ] `make test` and `make lint` pass.
- [ ] `docker compose up` serves the gallery, an invitation and the admin.
- [ ] Invitation links created before the change still work.
