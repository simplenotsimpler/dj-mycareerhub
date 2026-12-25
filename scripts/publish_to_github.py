import shutil
import subprocess

from django.conf import settings


def publish():
    subprocess.run(
        ['python', 'manage.py', 'distill', 'generate', '--collectstatic', '--force'],
        check=True,
    )
    print(
        f'\nPublished portfolio to GitHub pages repo: {settings.DISTILL_DIR}.')


def copy_docs():
    shutil.copy(settings.STATIC_SITE_CNAME, settings.DISTILL_DIR)
    print('\nCopied CNAME file to GitHub Pages publishing directory.')

    copy_docs_answer = input(
        '\nDo you want to copy the LICENSE and README to the Static Site Repo Directory? (yes/no): ')
    if copy_docs_answer.lower() in ['yes', 'y']:
        # copy license
        # https://builtin.com/data-science/copy-a-file-with-python
        try:
            shutil.copy(settings.STATIC_SITE_LICENSE,
                        settings.STATIC_SITE_REPO_DIR)

            # copy portfolio README
            shutil.copy(settings.STATIC_SITE_README,
                        settings.STATIC_SITE_REPO_DIR)

            print('\nCopied license & README to GitHub pages repo.')
        # updated from shutil.Error which won't catch this issue 
        except FileNotFoundError:
            print('Sorry, the license and/or README file does not exist.')


def run():
    publish()
    copy_docs()
