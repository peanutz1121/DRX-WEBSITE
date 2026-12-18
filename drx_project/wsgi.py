import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "drx_project.settings")
application = app = get_wsgi_application()

if os.environ.get("AUTO_MIGRATE"):  # on Vercel: keep the hosted database up to date
    try:
        from django.contrib.auth import get_user_model
        from django.core.management import call_command

        call_command("migrate", interactive=False, verbosity=0)
        name, pw = os.environ.get("DJANGO_SUPERUSER_USERNAME"), os.environ.get("DJANGO_SUPERUSER_PASSWORD")
        User = get_user_model()
        if name and pw and not User.objects.filter(username=name).exists():
            User.objects.create_superuser(name, os.environ.get("DJANGO_SUPERUSER_EMAIL", ""), pw)
    except Exception as exc:
        print("startup migrate failed:", exc)
