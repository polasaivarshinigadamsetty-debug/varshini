# Personal Education Portfolio

A responsive Django portfolio with a Bootstrap 5 front end and SQLite database. Manage every public profile detail, skill, education item, experience entry, project, profile photo, project image, and résumé from Django Admin. No database editing or code changes are needed for routine updates.

The visual direction takes cues from the education template gallery at [ThemeWagon](https://themewagon.com/theme-tag/education-template/): an academic introduction, clear sections, timeline, project cards, and warm accent colors. This is an original implementation, not a copied ThemeWagon template.

## Requirements

- Python 3.10 or newer
- Internet access for Bootstrap and Google Fonts CDN in the starter design

## Run on Windows

1. Unzip the project and open PowerShell in the `django-education-portfolio` folder.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install packages and create the SQLite tables:

   ```powershell
   python -m pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   ```

4. Start the website:

   ```powershell
   python manage.py runserver
   ```

5. Visit `http://127.0.0.1:8000/`. Sign in at `http://127.0.0.1:8000/admin/`.

## Add your content

In Admin, create the **Portfolio profile** first and fill in your name, role, headline, biography, contact information, portrait, résumé, and links. Then add Skills, Education, Experience, and Projects. Upload your own images; the image fields are optional. Only featured projects appear on the home page. The page hides sections with no entries.

Use a strong, unique admin password. This single-admin portfolio is designed for the owner to update through Admin; visitors do not get accounts or an upload form.

## Free hosting with PythonAnywhere

PythonAnywhere currently offers a limited free account with one web app, one worker, 512 MiB storage, and an account/app expiry after one month. Confirm current terms before choosing it. The free account is useful for a small demo, but it is not a permanent uptime guarantee. [Free account features](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) · [Plans](https://www.pythonanywhere.com/pricing/)

1. Create a PythonAnywhere account and upload this project folder (or clone your own GitHub repository) into your home directory.
2. Open a Bash console and create a virtual environment using a Python version supported by your account:

   ```bash
   cd ~/django-education-portfolio
   python3.12 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py collectstatic --noinput
   ```

   If `python3.12` is unavailable, choose a Python version shown in the account's Web tab and use its matching `pythonX.Y` command.

3. In the **Web** tab, add a new manual-config Django app and choose the same Python version. Set the source code and working directory to `/home/YOUR_USERNAME/django-education-portfolio` and the virtualenv to `/home/YOUR_USERNAME/django-education-portfolio/.venv`.
4. Edit the WSGI configuration file in the Web tab so it points to the project:

   ```python
   import os, sys
   project = '/home/YOUR_USERNAME/django-education-portfolio'
   if project not in sys.path:
       sys.path.insert(0, project)
   os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio_site.settings'
   os.environ['DJANGO_DEBUG'] = 'False'
   os.environ['DJANGO_ALLOWED_HOSTS'] = 'YOUR_USERNAME.pythonanywhere.com'
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```

5. In the Web tab's **Static files** section, map URL `/static/` to `/home/YOUR_USERNAME/django-education-portfolio/staticfiles` and `/media/` to `/home/YOUR_USERNAME/django-education-portfolio/media`.
6. Reload the web app. Visit `https://YOUR_USERNAME.pythonanywhere.com/` and `/admin/`.

Replace `YOUR_USERNAME` everywhere. Keep the SQLite `db.sqlite3` and `media/` files in your account's persistent home directory. Back them up regularly; `db.sqlite3` contains your portfolio entries and `media/` contains photos/resume. After code or CSS changes, upload the updated files, run `collectstatic --noinput` if static assets changed, then reload the app. Do not set `DEBUG=True` on a public site. Django recommends checking production settings and planning backups for uploaded media; see the [deployment checklist](https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/).

## SQLite and backups

SQLite is configured as the only database. On a host where your account files persist, it is suitable for a low-traffic personal portfolio. Do not put the database on temporary/ephemeral storage. Make copies of both `db.sqlite3` and `media/` before updates or migrations. Never commit the database, uploaded media, secret keys, or admin credentials to a public repository.

## Settings for another host

Set these environment variables on your host:

- `DJANGO_SECRET_KEY`: a long random secret value
- `DJANGO_DEBUG=False`
- `DJANGO_ALLOWED_HOSTS`: comma-separated host names
- `DJANGO_CSRF_TRUSTED_ORIGINS`: comma-separated full origins, such as `https://example.com`

Then run `python manage.py migrate` and `python manage.py collectstatic --noinput`. The host must provide persistent writable storage for SQLite and media uploads, plus a way to serve `/media/` files securely.
