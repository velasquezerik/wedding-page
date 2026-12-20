# Development

Install with `pipenv install --dev`, then create `.env` as in the [quick start](../README.md#quick-start).

## Commands

| Command | Description |
| --- | --- |
| `pipenv run server` | Development server |
| `pipenv run prod-server` | Gunicorn on port 8000 |
| `pipenv run makemigrations` / `migrate` | Database migrations |
| `pipenv run createsuperuser` | Create an administrator |
| `pipenv run shell` | Django shell |
| `pipenv run static` | Collect static files |
| `pipenv run celery` | Celery worker with autoreload |
| `pipenv run tests` | Tests |
| `pipenv run flake8` / `pipenv run isort .` | Style and import order |

## Tests

```bash
pipenv run tests
pipenv run pytest apps/misc/tests.py::test_parse_int   # one test
```

The tests cover upload access control and videos, besides a placeholder. pytest reads `pytest.ini`, so the `[tool:pytest]` section of `setup.cfg` is ignored.

## Layout

| Path | Contents |
| --- | --- |
| `apps/home/` | [Gallery](gallery.md) |
| `apps/invitation/` | [Invitations](invitations.md), and the 404 and 500 views |
| `apps/misc/` | Sample Celery task and management commands |
| `conf/` | Settings, URLs, WSGI and Celery |
| `templates/` | All page templates |

## Dependencies

`Pipfile` and `Pipfile.lock` are what Docker installs. Add packages with `pipenv install <package>`. `Requirements.txt` is a separate list kept by hand.
