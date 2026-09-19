import subprocess

"""
  Script to generate ERD for all models because I forget the command.
  Depends on Django Extensions graph_models
  https://django-extensions.readthedocs.io/en/latest/graph_models.html
  https://www.youtube.com/watch?v=EPlhAdxXH9I
  https://dev.to/ajitkumar/zero-effort-er-diagrams-in-django-auto-generate-directly-from-your-models-1ji3

"""


def run():
    subprocess.run(
        [
            'python',
            'manage.py',
            'graph_models',
            '-a',
            '-o',
            'documentation/erds/ERD.png',
        ],
        check=True,
    )
    print('ERD generated in: documentation/erds/ERD.png')
