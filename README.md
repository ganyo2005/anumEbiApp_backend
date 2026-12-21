# Anum Ebi Community — Backend

Django + Django REST Framework backend for the Anum Ebi Community app. Serves the admin-managed
chiefs/elders, products, community news, and events that the Flutter app (`anum_ebi_app`) reads.

## Local setup

```bash
# from this folder
venv\Scripts\python -m pip install -r requirements.txt
venv\Scripts\python manage.py migrate
venv\Scripts\python manage.py createsuperuser
venv\Scripts\python manage.py runserver
```

Admin panel: http://127.0.0.1:8000/admin/
API root: http://127.0.0.1:8000/api/

A `.env` file (gitignored) already holds local dev settings. Copy `.env.example` when deploying
and fill in real values (`SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `DATABASE_URL`).

## API endpoints

| Endpoint | Methods | Notes |
|---|---|---|
| `/api/chiefs/` | GET | List chiefs/elders (name, position, image_url), ordered for the carousel |
| `/api/products/` | GET, POST | List/advertise products (name, contact, image, image_url, posted_at) |
| `/api/news/` | GET | List community news articles with nested comments/replies |
| `/api/news/{id}/comments/` | POST | Add a comment or reply (`author`, `message`, optional `parent`) |
| `/api/events/` | GET | List upcoming events, ordered by date |

All list/detail reads are public (`AllowAny`). Writes are currently open too (product ads, news
comments) — add authentication before a public release if that becomes a concern.

## Admin-managed content

Everything in the table above is managed from `/admin/`:
- **Chiefs**: add name, position, photo, and an `order` to control carousel position.
- **Products**: toggle `is_published` to hide an ad until mobile money/bank payment is confirmed.
- **News articles**: add title/summary/body/image; comments and replies can be moderated inline.
- **Events**: title, description, location, date, optional image.

## Deployment

Chosen for cost: **PythonAnywhere** (~$5/mo Hacker plan, simplest, includes a database and custom
domain support) or **Railway** (~$5/mo usage-based, nicer git-based deploy, Postgres addon). Either
works with this project as-is:

1. Set environment variables from `.env.example` on the host (don't commit real secrets).
2. Set `DATABASE_URL` to the host's Postgres connection string (`dj-database-url` already wired in).
3. Run `python manage.py migrate` and `python manage.py createsuperuser` on the host.
4. Point your Namecheap domain's DNS at the host (A record or CNAME per the host's instructions),
   and add that domain to `ALLOWED_HOSTS`.
5. `python manage.py collectstatic` (whitenoise serves static files in production).

## Connecting the Flutter app

The Flutter app currently uses in-memory mock/live-API repositories (see
`anum_ebi_app/lib/data/repositories/`). To switch a domain over to this backend, add a
`Django*Repository` implementing the same abstract interface (e.g. `ChiefsRepository`) that calls
these endpoints with `package:http`, then swap the instance in
`anum_ebi_app/lib/data/repositories/app_repositories.dart`. No UI changes needed — that's exactly
what the repository abstraction was built for.
