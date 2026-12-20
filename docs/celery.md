# Celery

The Celery app is in `conf/celery.py`. Tasks go in `<app>/tasks.py` with `@shared_task`. There is only a sample task; no feature uses Celery yet.

- **With Docker:** `docker-compose up` starts Redis and a worker.
- **Without Docker:** start Redis, set `CELERY_BROKER_URL=redis://localhost:6379/0` and run `pipenv run celery`.
- **Without Redis:** set `CELERY_TASK_ALWAYS_EAGER=on`.

To queue the sample task, run `pipenv run python manage.py test_celery`. The `pipenv run test-celery` script is broken.

`celery_autoreload` is for development only: on each restart it kills every `bin/celery` process on the machine.
