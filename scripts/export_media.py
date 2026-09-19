import shutil
import sys
from pathlib import Path

import wslPath
from django.conf import settings

from .script_settings import (
    MEDIA_BACKUP_DIR,
)


def export_media():
    if Path('media').exists():
        media_path = Path(wslPath.wslpath(MEDIA_BACKUP_DIR)).expanduser(
        )
        print('\nExporting media to:')
        print(media_path)
        shutil.copytree('media', media_path, dirs_exist_ok=True)
    else:
        print('\n Skipping media export. Media path does not exist.')


def run():
    if settings.LOCAL:
        export_media()

    else:
        print("""
              Sorry, this is only for local config using SQLite database and storage.
              Quitting export local db data...
              """)
        sys.exit()
