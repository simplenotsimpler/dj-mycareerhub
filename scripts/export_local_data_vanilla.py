"""
Export local Django data to flattened vanilla JSON.
"""

import json
import sys
from io import StringIO
from pathlib import Path

import wslPath
from django.conf import settings
from django.core.management import CommandError, call_command

from .script_settings import (
    CURRENT_DB_STEM,
    FILE_TIMESTAMP,
    LOOKUP_TABLES,
    TARGET_APPS_LABELS,
    VANILLA_EXPORT_DIR,
)


def flatten_fixture_data(fixture_data):
    flattened_data = []

    for record in fixture_data:
        flattened_record = {
            'model': record['model'],
            'pk': record['pk'],
            **record['fields'],
        }
        flattened_data.append(flattened_record)

    return flattened_data


def export_vanilla_lookup_tables():
    # Export lookup tables separately.
    vanilla_path = (
        Path(wslPath.wslpath(VANILLA_EXPORT_DIR)).expanduser()
        / Path(
            f'{FILE_TIMESTAMP}_{CURRENT_DB_STEM}_lookup_tables_vanilla.json'
        )
    )

    print('\nExporting vanilla lookup table data to:')
    print(vanilla_path)

    try:
        fixture_output = StringIO()

        call_command(
            'dumpdata',
            LOOKUP_TABLES,
            indent=2,
            stdout=fixture_output,
        )

        fixture_data = json.loads(fixture_output.getvalue())
        vanilla_data = flatten_fixture_data(fixture_data)

        with open(vanilla_path, 'w', encoding='utf-8') as f:
            json.dump(
                vanilla_data,
                f,
                indent=2,
                ensure_ascii=False,
            )

    except (CommandError, json.JSONDecodeError) as e:
        print(f'Error exporting vanilla lookup data: {e}')
        input('Press Enter to return to the menu...')
        return


def export_data_vanilla():
    export_vanilla_lookup_tables()

    for app in TARGET_APPS_LABELS:
        vanilla_path = (
            Path(wslPath.wslpath(VANILLA_EXPORT_DIR)).expanduser()
            / Path(
                f'{FILE_TIMESTAMP}_{CURRENT_DB_STEM}_{app}_vanilla.json'
            )
        )

        print('\nExporting vanilla data to:')
        print(vanilla_path)

        try:
            fixture_output = StringIO()

            call_command(
                'dumpdata',
                app,
                indent=2,
                exclude=LOOKUP_TABLES,
                stdout=fixture_output,
            )

            fixture_data = json.loads(fixture_output.getvalue())
            vanilla_data = flatten_fixture_data(fixture_data)

            with open(vanilla_path, 'w', encoding='utf-8') as f:
                json.dump(
                    vanilla_data,
                    f,
                    indent=2,
                    ensure_ascii=False,
                )

        except (CommandError, json.JSONDecodeError) as e:
            print(f'Error exporting vanilla data: {e}')
            input('Press Enter to return to the menu...')
            return


def run():
    if settings.LOCAL:
        export_data_vanilla()
    else:
        print("""
              Sorry, this is only for local config using SQLite database and storage.
              Quitting export local db data...
              """)
        sys.exit()
