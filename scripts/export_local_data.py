"""
  Script exports data as fixtures location specified in .env > settings.py.
  Developed on WSL Ubuntu with goal of exporting to the Windows host.
  Not tested on other OS combinations. Feel free to adapt for your use case.

  Useful for backing up data so can easily reload data. May be useful if tweak data model and need to update fixture data accordingly before import.

"""

import sys
from pathlib import Path

import wslPath
from django.conf import settings
from django.core.management import CommandError, call_command

from .script_settings import (
    CURRENT_DB_STEM,
    FILE_TIMESTAMP,
    FIXTURES_EXPORT_DIR,
    LOOKUP_TABLES,
    TARGET_APPS_LABELS,
)


def export_fixtures_lookup_tables():
    # export lookup tables separately
    local_fixtures_path = Path(wslPath.wslpath(FIXTURES_EXPORT_DIR)).expanduser(
    ) / Path(f'{FILE_TIMESTAMP}_{CURRENT_DB_STEM}_lookup_tables.json')
    print('\nExporting lookup table fixtures to:')
    print(local_fixtures_path)
    try:
        with open(local_fixtures_path, 'w', encoding='utf-8') as f:
            call_command('dumpdata', LOOKUP_TABLES, indent=2,
                         stdout=f)
    except CommandError as e:
        print(f'Error exporting lookup fixture: {e}')
        input('Press Enter to return to the menu...')
        return


def export_fixtures():

    export_fixtures_lookup_tables()

    for app in TARGET_APPS_LABELS:
        local_fixtures_path = Path(wslPath.wslpath(FIXTURES_EXPORT_DIR)).expanduser(
        ) / Path(f'{FILE_TIMESTAMP}_{CURRENT_DB_STEM}_{app}.json')
        print('\nExporting fixtures to:')
        print(local_fixtures_path)

        # NOTE: indents but [] and first {} on same level (not sure why)
        try:
            """ 
            Implemented ChatGPT solution which is similar to: 
            # Source - https://stackoverflow.com/a/20480323
            # Posted by mgarabed, modified by community. See post 'Timeline' for change history
            # Retrieved 2026-02-07, License - CC BY-SA 4.0

            https://docs.djangoproject.com/en/6.0/ref/django-admin/#output-redirection

            """
            with open(local_fixtures_path, 'w', encoding='utf-8') as f:
                call_command('dumpdata', app, indent=2,
                             stdout=f, exclude=LOOKUP_TABLES)

        except CommandError as e:
            print(f'Error exporting fixture: {e}')
            input('Press Enter to return to the menu...')
            return


def run():
    if settings.LOCAL:
        export_fixtures()
    else:
        print("""
              Sorry, this is only for local config using SQLite database and storage.
              Quitting export local db data...
              """)
        sys.exit()
