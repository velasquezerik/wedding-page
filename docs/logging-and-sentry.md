# Logging and Sentry

The `django` and `apps` loggers write to the console and to `django.log` in `LOGS_ROOT`. The file rotates at 15 MB, keeping 10 old files.

The settings support Sentry through `USE_SENTRY=on` and `SENTRY_DSN`, but `sentry-sdk` is not installed, so turning it on stops the app. Add the package first.
