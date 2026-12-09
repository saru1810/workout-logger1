import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Workout_Logger.settings")

from django.core.wsgi import get_wsgi_application

app = get_wsgi_application()
