# Roadmap

Tasks for this project. Each has an ID, so it can become an issue.

**Priority:** P1 is a bug or security risk, P2 is planned work, P3 is an idea to consider.

Findings come from reading the code (December 2026).

## Suggested order

1. Close the security gaps (`SEC`) and protect the photos (`DATA`).
2. Add tests (`TEST`).
3. Modernize the project ([TPL-1](tasks/TPL-1-adopt-django-template.md)).
4. Fix the remaining bugs (`BUG`).
5. Improve images, then add features (`IMG`, `GAL`, `INV`).

## Security

- [x] **SEC-1 (P1)** Require a staff login for `/upload/`. Done in the code; the live site stays open until it is deployed.
- [ ] **SEC-2 (P1)** Check that uploaded files are images and limit their size. The upload view saves whatever it receives.
- [ ] **SEC-3 (P1)** Require `SECRET_KEY` outside development; a key is written in the code.
- [ ] **SEC-4 (P1)** Add `.dockerignore`, so images do not contain `.env` or `gcpCredential.json`.
- [ ] **SEC-5 (P2)** Decide who may see the gallery. It is public to anyone who finds the site.
- [ ] **SEC-6 (P2)** Accept "not coming" only by POST. A link preview or scanner that follows the link would change the RSVP.

## Data

- [ ] **DATA-3 (P1)** Find out where the live photos are stored and how the site is deployed, and record it in [Deployment](deployment.md).
- [ ] **DATA-1 (P1)** Back up the original photos and the database, turn on bucket versioning and test a restore.
- [ ] **DATA-2 (P2)** Use separate buckets for public static files and private photos.

## Bugs

- [ ] **BUG-1 (P2)** Validate the RSVP number: a non-number or a request without it causes an error, and a number above the passes is accepted.
- [ ] **BUG-2 (P2)** An invitation without a card image fails to load.
- [ ] **BUG-3 (P2)** The 404 and 500 handlers return status 200.
- [ ] **BUG-4 (P2)** Downloads are always labelled `image/png`.
- [ ] **BUG-5 (P2)** Photos have no order, so pages can repeat or skip them.
- [ ] **BUG-6 (P3)** `pipenv run test-celery` calls a command that does not exist.
- [ ] **BUG-7 (P3)** `setup.cfg` test settings are ignored because of `pytest.ini`.

## Tests

- [ ] **TEST-1 (P2)** Test the invitation views, saving uploads, download and gallery pagination.
- [ ] **TEST-2 (P2)** Run lint and tests in GitHub Actions.

## Modernization

- [ ] **TPL-1 (P2)** Adopt the Django starter template: Django 6.1, Python 3.14, uv, split settings and tooling. See [the task](tasks/TPL-1-adopt-django-template.md).
- [ ] **UI-1 (P2)** One responsive layout with a current Bootstrap for all pages, replacing Bootstrap 3 and 4.
- [ ] **UI-2 (P3)** Remove unused templates, static files and models (`home/index.html`, `Gallery`, `Event`), or put them to use.

## Images

- [ ] **IMG-1 (P2)** Serve responsive sizes in WebP or AVIF, without cropping in the full-screen view.
- [ ] **IMG-2 (P2)** Create the resized copies in a Celery task after upload, not on the first visit.
- [ ] **IMG-3 (P3)** Read EXIF data to fix orientation and sort by the time taken.
- [ ] **IMG-4 (P3)** Upload large batches straight to the bucket with signed URLs.
- [ ] **IMG-5 (P3)** Accept HEIC photos from iPhones.

## Gallery features

- [ ] **GAL-1 (P2)** Albums, such as ceremony and reception.
- [ ] **GAL-2 (P2)** Import photos that are already in the bucket.
- [ ] **GAL-3 (P3)** Guest uploads with approval before they appear.
- [ ] **GAL-4 (P3)** Download several photos or an album as a zip.
- [ ] **GAL-5 (P3)** Favourites and a slideshow.
- [x] **GAL-6 (P2)** Upload, play and download MP4 and WebM videos.
- [ ] **GAL-7 (P2)** Upload large videos straight to the bucket with resumable signed URLs, past Cloudflare's size limit.
- [ ] **GAL-8 (P3)** Create poster images and web-friendly copies of videos in a Celery task.

## Invitation features

- [ ] **INV-1 (P2)** Summary of confirmed, declined and pending guests, with CSV export.
- [ ] **INV-2 (P3)** A thank-you page for each invitation, linking to the photos.
- [ ] **INV-3 (P3)** Record when each guest answered.
