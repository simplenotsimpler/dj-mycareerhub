import time
from pathlib import Path

from django.apps import apps
from django.conf import settings

FILE_TIMESTAMP = time.strftime('%Y%m%d-%H%M%S')
CURRENT_DB = settings.DATABASES['default']['NAME']
CURRENT_DB_STEM = Path(CURRENT_DB).stem
CURRENT_DB_NAME = Path(CURRENT_DB).name
LOCAL_DB_BACKUP_DIR = settings.LOCAL_DB_BACKUP_DIR
FIXTURES_EXPORT_DIR = settings.FIXTURES_EXPORT_DIR
VANILLA_EXPORT_DIR = settings.VANILLA_EXPORT_DIR
LOCAL_APPS = settings.LOCAL_APPS
EXCLUDED_APPS = settings.EXCLUDED_APPS
LOOKUP_TABLES=settings.LOOKUP_TABLES
MEDIA_BACKUP_DIR = settings.MEDIA_BACKUP_DIR


TARGET_APPS = [
    app for app in apps.get_app_configs()
    if app.label in [cfg.split('.')[0] for cfg in LOCAL_APPS]
    and app.label not in EXCLUDED_APPS
]

TARGET_APPS_LABELS = [app.label for app in TARGET_APPS]
TARGET_APPS_NAMES = [app.name for app in TARGET_APPS]
