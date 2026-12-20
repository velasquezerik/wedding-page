# Gallery

Code: `apps/home/`, templates in `templates/home/`.

| Page | Address | What it does |
| --- | --- | --- |
| Gallery | `/` | Shows 30 photos per page, with a full-screen viewer (baguetteBox) |
| Download | `/download/<id>/` | Sends the original file as an attachment |
| Videos | `/videos/` | Plays videos, 12 per page |
| Video download | `/videos/download/<id>/` | Sends the video as an attachment |
| Upload | `/upload/` | Adds photos and videos. Requires a staff account, such as the administrator |

## Photos

A `Photo` has a UUID and an image, stored under `images/`. You can also manage photos in the admin.

The gallery shows `Photo.image_resize`: an 800×600 JPEG at quality 60, cropped to fill. django-imagekit creates it the first time it is needed and saves it in the same storage as the original. The full-screen viewer shows this same cropped copy, so the whole original is only available through Download.

The browser loads images straight from storage. Downloads pass through Django.

The `Gallery` model exists but photos are not linked to it, so there are no albums.

## Videos

A `Video` has an optional title and a file, stored under `videos/`. Upload files at `/upload/` or in the admin; titles are set in the admin. Videos are public, like the photos, and listed oldest upload first.

- **Formats:** MP4 and WebM. The upload checks the extension and the start of the file, not the codec. H.264 with AAC audio in MP4 plays most widely. Convert iPhone `.mov` or HEVC files first, for example:

  ```bash
  ffmpeg -i input.mov -c:v libx264 -pix_fmt yuv420p -c:a aac -movflags +faststart output.mp4
  ```

- **Size:** the live site is behind Cloudflare, which [limits each upload request](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/4xx-client-error/error-413) to 100 MB on Free and Pro plans and 200 MB on Business. Larger videos cannot be uploaded through the site yet.
- **Playback:** videos are not re-encoded, so visitors download them at full quality. Safari needs a server that supports range requests. Django's development server does not; Google Cloud Storage does.
- **Downloads** pass through Django, so a slow download of a large video can exceed Gunicorn's time limit.
