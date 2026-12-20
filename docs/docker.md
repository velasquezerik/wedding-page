# Docker

`docker-compose.yml` defines three services:

| Service | Runs |
| --- | --- |
| `web` | The development server on port 8000 |
| `worker` | Celery with autoreload |
| `redis` | The task broker, reachable as `cache` |

There is no database or nginx service. `nginx/default.conf` is not used.

## Setup

1. Create a PostgreSQL database on your machine.
2. Create `.env` as in the [quick start](../README.md#quick-start), adding `web` to `ALLOWED_HOSTS`.
3. Create `.env.docker`, which overrides values inside the containers:

   ```text
   DATABASE_URL=postgres://<user>:<password>@<host>:5432/<database>
   ```

   On Docker Desktop, `<host>` is `host.docker.internal`.

4. Start and prepare the database:

   ```bash
   docker-compose up
   docker-compose run --rm web python manage.py migrate
   docker-compose run --rm web python manage.py createsuperuser
   ```

Open <http://127.0.0.1:8000>.

## Common commands

| Command | Description |
| --- | --- |
| `docker-compose logs -f web` | Follow the logs |
| `docker-compose exec web bash` | Open a shell in the running container |
| `docker-compose build` | Rebuild after changing dependencies |
| `docker-compose down` | Stop everything |

**Warning:** there is no `.dockerignore`, so a built image includes `.env` files and `gcpCredential.json`. Do not share or push the image.
