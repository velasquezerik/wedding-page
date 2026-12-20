# Configuration

Settings are in `conf/settings.py` and are read from environment variables with [django-environ](https://django-environ.readthedocs.io/). The settings do not load `.env` themselves. `pipenv run` and Docker Compose load it; with a bare `python manage.py`, only your shell variables apply.

| Name | Default | Description |
| --- | --- | --- |
| `ENV` | `prod` | `dev`, `test`, `qa` or `prod`. `dev` adds django-extensions |
| `DEBUG` | `off` | Django debug mode |
| `SECRET_KEY` | a key written in the code | Signing key. Always set it on a server |
| `ALLOWED_HOSTS` | empty | Host names the site may serve |
| `CSRF_TRUSTED_ORIGINS` | empty | Origins trusted for form posts, with scheme |
| `DATABASE_URL` | `sqlite:///db.sqlite3` | See [Database](database.md) |
| `LANGUAGE_CODE` | `en-us` | Language |
| `TIMEZONE` | `UTC` | Time zone, such as `Europe/Madrid` |
| `USE_I18N`, `USE_TZ` | `on` | Translations, time zone aware dates |
| `DEFAULT_FROM_EMAIL` | `no-reply@example.com` | Sender address |
| `EMAIL_BACKEND` | SMTP | Email backend. No feature sends email yet |
| `LOGIN_URL`, `LOGIN_REDIRECT_URL` | `/login/`, `/` | No login page exists yet |
| `CELERY_BROKER_URL` | `redis://cache` | See [Celery](celery.md) |
| `CELERY_TASK_ALWAYS_EAGER` | `off` | Run tasks immediately |
| `STATIC_URL`, `STATIC_ROOT` | `/static/`, `static/` | See [Static and media files](static-and-media.md) |
| `MEDIA_URL`, `MEDIA_ROOT` | `/media/`, `media/` | Uploaded files |
| `USE_STORAGE` | `off` | Use Google Cloud Storage |
| `GS_BUCKET_NAME` | placeholder | Bucket name |
| `LOGS_ROOT` | `logs/` | Log folder |
| `USE_SENTRY`, `SENTRY_DSN` | `off`, none | See [Logging and Sentry](logging-and-sentry.md) |

`ROOT_URLCONF`, `WSGI_APPLICATION` and `DEFAULT_AUTO_FIELD` can also be set but rarely need to be. Booleans accept `on` and `off`; lists are comma-separated.
