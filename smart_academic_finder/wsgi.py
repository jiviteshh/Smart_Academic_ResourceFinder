"""
WSGI config for smart_academic_finder project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smart_academic_finder.settings')

application = get_wsgi_application()
