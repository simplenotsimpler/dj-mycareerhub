"""
Script copies the local sqlite database to location specified in .env > settings.py. 
Developed on WSL Ubuntu with goal of copying to the Windows host.
Not tested on other OS combinations. Feel free to adapt for your use case.

"""

import shutil
import sys
from pathlib import Path

import wslPath
from django.conf import settings

from .script_settings import (
    CURRENT_DB_NAME,
    CURRENT_DB_STEM,
    FILE_TIMESTAMP,
    LOCAL_DB_BACKUP_DIR,
)

# Source - https://stackoverflow.com/questions/10607688/how-to-create-a-file-name-with-the-current-date-time-in-python
# Posted by Levon, modified by community. See post 'Timeline' for change history
# Retrieved 2025-12-24, License - CC BY-SA 3.0

# Use r in front of docstrings that have Windows paths - see https://discuss.python.org/t/getting-syntax-errors-in-docstrings-how-to-fix/50104

def copy_local_db():

    # wslPath.wslpath returns a string - https://github.com/akikuno/wslPath/blob/main/src/wslPath/main.py
    # expanduser in case local path uses ~ on Linux paths. does not work w/ Windows home variables, e.g. %USERPROFILE% (CMD) or $HOME (PowerShell).

    local_backup_path = Path(wslPath.wslpath(LOCAL_DB_BACKUP_DIR)).expanduser(
    ) / Path(f'{FILE_TIMESTAMP}_{CURRENT_DB_STEM}.sqlite3')

    # NOTE: does not need to be escaped because passed as a Path object
    shutil.copy(CURRENT_DB_NAME, local_backup_path)
    print(f'\n{CURRENT_DB_NAME} copied to {local_backup_path}')


def run():
    if settings.LOCAL:
        copy_local_db()
    else:
        print("""
              Sorry, this is only for local config using SQLite database.
              Quitting backup local db...
              """)
        sys.exit()
