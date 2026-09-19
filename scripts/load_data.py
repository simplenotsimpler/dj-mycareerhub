"""
    Menu algorithm adapted from the following. Originally developed in menu-app repos.
    https://python-forum.io/thread-9200.html
    https://www.reddit.com/r/learnpython/comments/zk8kld/can_you_use_a_dictionary_to_pick_a_function_to_run/
"""

import shutil

from django.core.management import call_command
from django.core.management.base import CommandError
from django.db import connection
from django.db.utils import OperationalError

# NOTE: called via individual commands to ensure loads in correct order for foreign keys

""" Check that migrations have been applied """


def migrations_applied():
    """
    Returns False if migrations have not been run.
    Works across SQLite, PostgreSQL, and MySQL.
    """
    try:
        tables = connection.introspection.table_names()
        if 'django_migrations' not in tables:
            return False

        with connection.cursor() as cursor:
            cursor.execute('SELECT COUNT(*) FROM django_migrations;')
            return cursor.fetchone()[0] > 0
    except OperationalError:
        return False


def confirm_migrations_or_exit():
    if migrations_applied():
        return

    print(
        """
WARNING: Database migrations do not appear to have been applied.
This commonly happens after running reset_db.

You should run:
  python manage.py migrate
"""
    )

    print('Aborting load_data.')
    input('Press Enter to return to the previous menu...')
    # Exit with success so subprocess.run(check=True) treats this expected abort as a clean return to the main menu.
    raise SystemExit(0)


def load_fixture(fixture):
    if not fixture:
        print('Error: Fixture must be provided')
        input('Press Enter to return to the menu...')
        return

    try:
        print(f'\nLoading {fixture}')
        call_command('loaddata', fixture)
    except CommandError as e:
        print(f'Error loading fixture: {e}')
        input('Press Enter to return to the menu...')


def load_lookup_tables():
    load_fixture('lookup_tables.json')


def load_core_sample_data():
    load_fixture('sample_data_0_core.json')


def load_resumes_sample_data():
    load_fixture('sample_data_1_resumes.json')


def copy_portfolio_sample_media():
    # creates the media folder (if needed), continues if directory exists, and overwrites files. this is okay since this is for sample data.
    print('\nCreating media folder (if needed) & copying sample media')
    shutil.copytree('sample_media', 'media', dirs_exist_ok=True)


def load_portfolio_sample_data():
    load_fixture('sample_data_2_portfolio.json')


def load_all():
    load_lookup_tables()
    load_core_sample_data()
    load_resumes_sample_data()
    copy_portfolio_sample_media()
    load_portfolio_sample_data()


def goodbye():
    print('Quitting load_data.')


menu = {
    'A': {'description': 'Load default lookup tables', 'action': load_lookup_tables},
    'B': {'description': 'Load core sample data', 'action': load_core_sample_data},
    'C': {'description': 'Load resumes sample data', 'action': load_resumes_sample_data},
    'D': {'description': 'Copy portfolio sample media', 'action': copy_portfolio_sample_media},
    'E': {'description': 'Load portfolio sample data', 'action': load_portfolio_sample_data},
    'F': {'description': 'Load all of the above', 'action': load_all},
    'Q': {'description': 'Quit', 'action': None}
}


def display_menu():
    print('\nLoad Data Menu:')
    for option, details in menu.items():
        print(f"{option} : {details['description']}"
              )


def run():

    confirm_migrations_or_exit()

    while True:
        display_menu()
        option = input('Select an option: ').upper()
        if option in menu:
            print(f"You have chosen {menu[option]['description']}")
            if option == 'Q':
                goodbye()
                break
            menu[option]['action']()
        else:
            # need in else. otherwise, this gets called regardless
            print('Sorry, that option is not available, please make another selection')
