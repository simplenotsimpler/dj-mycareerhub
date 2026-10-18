import shutil
from pathlib import Path

import wslPath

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
    export_media()
