"""
WSGI entry point: how a production web server (for example gunicorn)
runs QUICK MARKET. Not used when you run "python manage.py runserver".
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "quickmarket.settings")

application = get_wsgi_application()
