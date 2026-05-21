"""
Run this to set up the project fresh:
  python setup.py
"""
import subprocess, sys

print("=== Timber ERP Setup ===")
subprocess.run([sys.executable, "manage.py", "migrate"])
subprocess.run([sys.executable, "manage.py", "shell", "-c",
    "from django.contrib.auth.models import User; User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin','admin@timber.com','admin123'); print('Admin: admin / admin123')"])
print("\nSetup complete! Run: python manage.py runserver")
