# Deployment

The site is live at <https://heyzelortega.erikvelasquez.com/>, behind Cloudflare, with HTTP redirected to HTTPS. How it is hosted and released is not recorded in this repository.

Seen from outside on 2026-12-20:

- Static files come from the Google Cloud Storage bucket `heyzelyerik-prod`.
- Photos are served from the site's own `/media/` address, not directly from the bucket. This differs from what `USE_STORAGE=on` in this repository would be expected to do, so check how production stores them.
- `/upload/` is open without signing in. The code now requires a staff account, but this takes effect only once deployed.

**The project is not ready to be deployed safely.** Fix the P1 items in the [roadmap](roadmap.md) first.

Then:

- Run `python manage.py migrate` on each release; videos need migration `home.0004_video`.
- Set `ENV=prod`, `DEBUG=off`, a new `SECRET_KEY`, `ALLOWED_HOSTS` and `CSRF_TRUSTED_ORIGINS`.
- Run Gunicorn (`pipenv run prod-server`), not `runserver`.
- Serve the site over HTTPS. The settings do not enforce it yet.
- Turn on [Google Cloud Storage](static-and-media.md#google-cloud-storage), since Django does not serve uploads with `DEBUG=off`.
- Use PostgreSQL and back it up.
