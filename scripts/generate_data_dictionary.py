from pathlib import Path

from .script_settings import TARGET_APPS

OUTPUT_PATH = Path('documentation/data-dictionary.md')


def generate_data_dictionary(target_apps):
    lines = ['# Data Dictionary\n']
    lines.append(
        '> **Note:** The `reports` app contains only proxy models for reporting and admin views. '
        'It does not define additional database tables, so it is not included in this data dictionary.\n'
    )

    for app in target_apps:
        lines.append(f'## App: {app.label}\n')

        for model in app.get_models():
            lines.append(f'### Model: {model.__name__}\n')
            if is_singleton_model(model):
                lines.append(
                    '> Note: Singleton model (application-enforced, max 1 row)\n')

            lines.append(
                '| Field | Type | Null | Blank | Default | Related Model |')
            lines.append(
                '|-------|------|------|-------|---------|---------------|')

            for field in model._meta.get_fields():
                lines.append(format_field(field))
            lines.append('')

    write_file(OUTPUT_PATH, lines)


def is_singleton_model(model):
    return any(base.__name__ == 'SingletonModel' for base in model.__mro__)


def format_field(field):
    field_name = field.name

    base_type = field.get_internal_type()
    max_length = getattr(field, 'max_length', None)
    field_type = f'{base_type}({max_length})' if max_length else base_type

    null = getattr(field, 'null', False)
    blank = getattr(field, 'blank', False)

    default = getattr(field, 'default', None)
    if callable(default):
        default = default.__name__

    related_model = getattr(field, 'related_model', None)
    related_model_name = (
        f'{related_model._meta.app_label}.{related_model.__name__}'
        if related_model else ''
    )

    return (
        f'| {field_name} | {field_type} | {null} | {blank} | '
        f'{default} | {related_model_name} |'
    )


def write_file(path, content_lines):
    path.write_text('\n'.join(content_lines), encoding='utf-8')


def run():
    generate_data_dictionary(TARGET_APPS)
    print(f'Data dictionary generated at {OUTPUT_PATH.resolve()}')
