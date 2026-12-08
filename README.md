# QUICK MARKET

Buy and sell safely in Cameroon. Buyers pay with MTN MoMo or Orange Money,
and QUICK MARKET holds the money until the buyer confirms they received the item.

## Status

- **Live site today:** the static HTML pages at the root of this repo
  (`index.html`, `shop.html`, `style.css`, ...), published by GitHub Pages.
- **In progress:** the Python version, built with [Django](https://www.djangoproject.com/).
  It will replace the static site once it is deployed to a Python host.

## Run the Django app on your computer (Windows)

You need Python 3.12 or newer. In a terminal opened in the project folder:

```
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
```

Open `.env` and replace `change-me` with a long random secret. The command
that generates one is written in the file. Then:

```
.venv\Scripts\python manage.py migrate
.venv\Scripts\python manage.py createsuperuser
.venv\Scripts\python manage.py runserver
```

- Site: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/ (log in with the account from `createsuperuser`)

Stop the server with `Ctrl+C`.

To fill an empty database with the six sample laptops and consoles (for testing only):

```
.venv\Scripts\python manage.py load_sample_listings
```

## Add, edit or hide listings

In the admin panel, open **Marketplace > Listings**. Use **Add listing** for a new item.
Untick **Is active** to hide a listing that was sold or withdrawn.

## Run the automated tests

```
.venv\Scripts\python manage.py test
```

Run them before every push: if one fails, something that used to work is broken.

## Project layout

| Path | What it is |
|---|---|
| `manage.py` | Django's command-line tool |
| `quickmarket/settings.py` | App settings; secrets come from `.env` |
| `quickmarket/urls.py` | Which web address shows which page |
| `marketplace/` | The marketplace app: listings, homepage, shop and listing pages |
| `accounts/` | QUICK MARKET users (our own user model) |
| `media/` | Photos uploaded for listings; stays on your computer, not on GitHub |
| `templates/` | Page templates; `base.html` holds the header and footer shared by every page |
| `static/` | CSS, JavaScript and site images used by the Django app |
| `requirements.txt` | Python packages to install |
| `.env.example` | Template for your private `.env` file |
| `index.html`, `shop.html`, `style.css`, ... | Current static site on GitHub Pages, being replaced by the Django version |

## Golden rule

Never commit `.env` or any real API key. GitHub is public: anything pushed can be copied.
`.gitignore` already keeps `.env` out of git.
