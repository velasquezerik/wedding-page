# Users and admin

The project uses Django's default users. The admin, at `/admin/`, and the upload page, at `/upload/`, require a staff account. Guests have no accounts.

Create an administrator with `pipenv run createsuperuser`.

The admin manages invitations, events, photos, videos and galleries.
