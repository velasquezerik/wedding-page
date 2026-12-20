# Static and media files

## Local

Keep CSS, JavaScript and design images in `apps/<app>/static/<app>/`. The top-level `static/` is where `pipenv run static` collects them; it is committed, but don't edit it by hand. Uploads go to `media/`. With `DEBUG=off`, Django does not serve uploads.

## Google Cloud Storage

With storage on, both uploads and static files go to one bucket.

1. Create a bucket and a service account that can read and write its objects.
2. Save the account's key as `gcpCredential.json` in the project root. Never commit it.
3. Set:

   ```text
   USE_STORAGE=on
   GS_BUCKET_NAME=<bucket>
   ```

4. Run `pipenv run static` to upload the static files.

Files are stored under `images/` (photos), `videos/` and `cards/` (invitation cards). Turning storage on does not move existing local files; copy `media/` to the bucket yourself.

The project does not change django-storages' default access settings, under which file addresses are signed and expire.

The bucket is the only repository of the photos unless you keep another copy. Turn on object versioning and keep a backup of the originals.
