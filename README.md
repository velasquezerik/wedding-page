# Wedding Page

A website for Heyzel and Erik's wedding, live at <https://heyzelortega.erikvelasquez.com/>. It does three things:

- **Photo gallery:** view and download the wedding photos.
- **Videos:** play and download wedding videos.
- **Photo repository:** upload photos and keep them in a Google Cloud Storage bucket.
- **Invitations:** manage the invitations sent to guests and collect their RSVPs.

Built with Django 4.2 on Python 3.12, with Pillow and django-imagekit for images, django-storages for the bucket, and Celery with Redis for background tasks (not yet used by any feature).

## Quick start

This runs the site on your machine with SQLite and local file storage. You need Python 3.12 and Pipenv.

```bash
pipenv install --dev
```

Create a `.env` file:

```text
ENV=dev
DEBUG=on
SECRET_KEY=change-me-to-a-long-random-string
ALLOWED_HOSTS=localhost,127.0.0.1
```

Then:

```bash
pipenv run migrate
pipenv run createsuperuser
pipenv run server
```

| Page | Address |
| --- | --- |
| Gallery | <http://127.0.0.1:8000/> |
| Videos | <http://127.0.0.1:8000/videos/> |
| Upload | <http://127.0.0.1:8000/upload/> |
| Admin | <http://127.0.0.1:8000/admin/> |
| Invitation | `http://127.0.0.1:8000/invitation/<id>/` |

`/upload/` requires an admin account. Other security tasks are still open: see [the roadmap](docs/roadmap.md).

## Documentation

- [Gallery](docs/gallery.md): photos, videos, upload and download
- [Invitations](docs/invitations.md): creating invitations and reading RSVPs
- [Configuration](docs/configuration.md): environment variables
- [Development](docs/development.md): commands, tests and code layout
- [Docker](docs/docker.md)
- [Database](docs/database.md)
- [Static and media files](docs/static-and-media.md): local folders and the Google Cloud Storage bucket
- [Templates](docs/templates.md)
- [Users and admin](docs/users-and-admin.md)
- [Celery](docs/celery.md)
- [Logging and Sentry](docs/logging-and-sentry.md)
- [Deployment](docs/deployment.md)
- [Roadmap](docs/roadmap.md): bugs, planned updates and feature ideas

## License

See [LICENSE](LICENSE).
