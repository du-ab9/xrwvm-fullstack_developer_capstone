#!/bin/sh
python manage.py migrate --noinput
python manage.py createsuperuser --noinput || true
exec gunicorn --bind :8000 --workers 2 --timeout 120 djangoproj.wsgi
