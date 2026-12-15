<<<<<<< HEAD
# Reddit Clone
=======
# Reddit Clone 
>>>>>>> origin/main

A Reddit-style app built with Django and PostgreSQL. It has three apps:

- `home`: the home page
- `communities`: communities and their posts
- `accounts`: log in and log out

## Requirements

- Python 3.12+
- PostgreSQL 15+

## Setup

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Install and start PostgreSQL. On macOS with Homebrew:

   ```bash
   brew install postgresql@15
   brew services start postgresql@15
   ```

   For other systems, see https://www.postgresql.org/download/.

4. Create a database and a user for the project:

   ```bash
   psql postgres
   ```

   ```sql
   CREATE USER reddit_user WITH PASSWORD 'choose-a-password';
   CREATE DATABASE reddit_clone OWNER reddit_user;
   \q
   ```

5. Create a `.env` file in the project root (next to `manage.py`):

   ```
   SECRET_KEY=your-secret-key
   DEBUG=True

   DB_NAME=reddit_clone
   DB_USER=reddit_user
   DB_PASSWORD=choose-a-password
   DB_HOST=localhost
   DB_PORT=5432
   ```

   Generate a secret key with:

   ```bash
   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
   ```

   `.env` is gitignored. Never commit it.

6. Create the database tables:

   ```bash
   python manage.py migrate
   ```

7. Create an admin user, so you can log in and add communities and posts at `/admin/`:

   ```bash
   python manage.py createsuperuser
   ```

## Run

```bash
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in a browser.

## Tests

```bash
python manage.py test
```
