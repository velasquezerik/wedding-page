# Changelog

## Pending

## 2026-12-20: feature/videos-and-docs

- Added `docs/roadmap.md` with task TPL-1 (adapt the project to the Django starter template) and its plan in `docs/tasks/`.
- Rewrote `README.md`, added guides in `docs/` and expanded `docs/roadmap.md` with bugs, security, modernization and feature tasks.
- Recorded the live site address and what a read-only check of it showed.
- Required a staff (admin) login on `/upload/`, with tests in `apps/home/tests.py`.
- Added video upload, playback and download (`Video` model, migration `home.0004_video`, `/videos/`).
