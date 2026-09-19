import subprocess

"""Menu serves as an entry point so don't have to type long command when using Django Extensions RunScript to run particular scripts"""

# https://raspberrypi.stackexchange.com/questions/17017/how-do-i-run-a-command-line-command-in-a-python-script

def run_script(script_name=None):

    # https://www.digitalocean.com/community/tutorials/python-system-command-os-subprocess-call
    subprocess.run(['python', 'manage.py', 'runscript',
                   script_name], check=True,)


def run_load_data():
    run_script('load_data')


def run_export_local_data():
    run_script('export_local_data')


def run_export_local_data_vanilla():
    run_script('export_local_data_vanilla')


def run_export_media():
    run_script('export_media')


def run_publish_to_github():
    run_script('publish_to_github')


def run_backup_local_db():
    run_script('backup_local_db')


def run_generate_erd():
    run_script('generate_erd')


def run_generate_data_dictionary():
    run_script('generate_data_dictionary')


menu = {
    '1': {'description': 'Load data', 'action': run_load_data},
    '2': {'description': 'Export local data (only)', 'action': run_export_local_data},
    '3': {'description': 'Export local data vanilla JSON', 'action': run_export_local_data_vanilla},
    '4': {'description': 'Backup local db (whole db)', 'action': run_backup_local_db},
    '5': {'description': 'Export media', 'action': run_export_media},
    '6': {'description': 'Generate ERD of all models', 'action': run_generate_erd},
    '7': {'description': 'Generate data dictionary', 'action': run_generate_data_dictionary},
    'P': {'description': 'Publish to your GitHub Repo', 'action': run_publish_to_github},
    'Q': {'description': 'Quit', 'action': None}
}


def display_menu():
    print('\nMain Menu:')
    for option, details in menu.items():
        print(f"{option} : {details['description']}"
              )


def goodbye():
    print('Goodbye')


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
