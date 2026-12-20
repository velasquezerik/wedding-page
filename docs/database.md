# Database

Set with `DATABASE_URL`. Without it, SQLite is used, in `db.sqlite3`.

For PostgreSQL:

```text
DATABASE_URL=postgres://<user>:<password>@<host>:5432/<database>
```

Percent-encode special characters in the password.

The database holds invitations and photo records; the image files are in [storage](static-and-media.md). Back up both.
