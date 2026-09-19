import inspect
from datetime import date, datetime
from uuid import uuid4

import magic
from django import forms
from django.apps import apps
from django.contrib import admin
from django.contrib.admin.options import InlineModelAdmin
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import F, Max
from django.forms import Textarea
from PIL import Image

"""
    HELPERS
"""


def get_sort_order():
    # NOTE: was not able to get this to work as a mixin
    # sorting end_date first results in my high school job not being oldest
    # return F('end_date').desc(nulls_first=True), F('start_date').desc(nulls_first=True)
    return F('start_date').desc(nulls_first=True), F('end_date').desc(nulls_first=True)


def get_registered_inline_models():
    # https://stackoverflow.com/questions/10543032/how-to-show-all-model-fields-in-the-admin-page
    """
    Find all model classes used in registered inline admin classes.
    """
    inline_models = set()

    # Check all admin classes registered so far
    for model, admin_class in admin.site._registry.items():
        # ignore model not accessed - everything works
        for inline in getattr(admin_class, 'inlines', []):
            # Inline can be a class or instance — normalize
            inline_class = inline if inspect.isclass(
                inline) else inline.__class__

            if issubclass(inline_class, InlineModelAdmin):
                try:
                    inline_model = inline_class.model
                    if inline_model:
                        inline_models.add(inline_model)
                except AttributeError:
                    pass

    return inline_models


def register_current_app_models():
    """
      automatically register models
      https://tomdekan.com/articles/automatically-register-django-admin-models      
    """
    """
      Register any unregistered app models. We call this function    after registering any custom admin classes.
    """
    models_to_ignore = [
        'admin.LogEntry',
        'contenttypes.ContentType',
        'sessions.Session',
        'authtoken.TokenProxy',
        # We automatically register the authtoken app models.
        'authtoken.Token',
    ]

    current_module = inspect.getmodule(inspect.stack()[1][0])
    app_config = apps.get_containing_app_config(current_module.__name__)
    if not app_config:
        raise RuntimeError(
            f'Could not determine app for module {current_module.__name__}')

    inline_models = get_registered_inline_models()
    app_models = app_config.get_models()

    for model in app_models:
        try:
            # if model._meta.label in models_to_ignore:
            if (
                model._meta.label in models_to_ignore or
                model in inline_models
            ):
                continue
            else:
                class ModelAdmin(FormOverridesMixin, ListDisplayMixin, admin.ModelAdmin):
                    pass

                admin.site.register(model, ModelAdmin)
        except admin.sites.AlreadyRegistered:
            pass


def format_date_display(value, date_label='Present'):
    if value is None:
        return date_label

    if isinstance(value, str):
        try:
            value = datetime.fromisoformat(value)
        except ValueError:
            return value  # return as-is if not parseable

    if isinstance(value, (date, datetime)):
        return value.strftime('%b %Y')

    return ''


def validate_maximum_size(width=None, height=None):
    # https://odwyer.software/blog/how-to-validate-django-imagefield-dimensions
    # does not work - receive error ValueError: Could not find function validator in common.utils.
    def validator(image):
        error = False
        if width is not None and image.width > width:
            error = True
        if height is not None and image.height > height:
            error = True
        if error:
            raise ValidationError(
                [f'Size should be less than {width} x {height} pixels.']
            )

    return validator


def validate_favicon(image):
    """ 
        Adapted from:       
        https://stackoverflow.com/questions/3648421/only-accept-a-certain-file-type-in-filefield-server-side
        https://www.youtube.com/watch?v=UcUm82jWeKc

        Only accept PNG files as .ico are no longer reliable per:
        https://stackoverflow.com/questions/48956465/favicon-standard-2024-svg-ico-png-and-dimensions
        https://blog.vannsl.io/blog/the-surprisingly-weird-world-of-favicons/

        NOTE: includes file extension validation
    """

    allowed_mime_type = 'image/png'
    allowed_sizes = [(32, 32), (64, 64)]

    # file extension validation
    if not image.name.lower().endswith('.png'):
        raise ValidationError('Only PNG files are allowed.')

    mime_type = magic.from_buffer(image.read(2048), mime=True)
    image.seek(0)
    if mime_type != allowed_mime_type:
        raise ValidationError('File content must be a valid PNG image.')

    img = Image.open(image)
    if img.size not in allowed_sizes:
        raise ValidationError('Favicon must be exactly 32x32 or 64x64 pixels.')


"""
    MIXINS
"""


class UUIDPrimaryKeyModelMixin(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid4,
        editable=False
    )

    class Meta:
        abstract = True


class FormOverridesMixin:
    formfield_overrides = {
        models.TextField: {'widget': Textarea(attrs={'rows': 3, 'cols': 75})},
    }


class AdminMediaMixin:
    class Media:
        css = {
            'all': ['admin/css/toggle_end_date.css', 'admin/css/toggle_current_reference.css', 'admin/css/custom_changelists.css'],

        }
        js = ['admin/js/toggle_end_date.js', 'admin/js/validate_iso_date.js',
              'admin/js/toggle_current_reference.js']


class ListDisplayMixin:
    def __init__(self, model, admin_site):
        self.list_display = [
            field.name for field in model._meta.fields if field.name != 'id']
        self.list_display_links = [
            field.name for field in model._meta.fields if field.name != 'id'
        ]
        super().__init__(model, admin_site)


class FormatDatesMixin(models.Model):
    class Meta:
        # prevent db table from being created
        abstract = True

    @property
    def start_date_formatted(self):
        return format_date_display(self.start_date, date_label='')

    @property
    def end_date_formatted(self):
        return format_date_display(self.end_date)


class TitleCaseFieldsMixin(models.Model):
    # Ensure saved in title case in db
    title_case_fields = []  # List of field names to title-case

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        for field in self.title_case_fields:
            value = getattr(self, field, None)
            if isinstance(value, str):
                setattr(self, field, value.title())
        super().save(*args, **kwargs)


class ReadOnlyAdminMixin:
    def has_add_permission(self, request, obj=None):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


class StaffRequiredMixin(LoginRequiredMixin, PermissionRequiredMixin):
    permission_required = 'is_staff'


class DefaultForeignKeyAdminMixin:
    """
    Admin mixin that preselects a default FK value on object creation only.

    - Applies ONLY on add views
    - Does NOT override existing values on edit
    """
    default_fk_fields = ()
    default_fk_ordering = ()

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if (
            db_field.name in self.default_fk_fields
            and request.resolver_match.url_name.endswith('_add')
        ):
            model = db_field.remote_field.model
            obj = model.objects.order_by(*self.default_fk_ordering).first()
            if obj:
                kwargs.setdefault('initial', obj.pk)

        return super().formfield_for_foreignkey(db_field, request, **kwargs)


""" 
    REUSABLE FORMS
"""


class MinMaxModelForm(forms.ModelForm):
    """
    Base ModelForm that applies explicit min/max widget attrs.

    NOTES:
    - Form used b/c mixin does not apply to list_editable form.
    - Must be wired to both:
        -- form = YourAdminForm
        -- def get_changelist_form(self, request, **kwargs):
           return YourAdminForm

    REFERENCES:
    - Django ModelForm inheritance:
      https://docs.djangoproject.com/en/5.2/topics/forms/modelforms/#form-inheritance

    - Creating reusable base ModelForms:
      https://stackoverflow.com/questions/32576348/how-can-i-create-django-modelform-for-an-abstract-model

    - Admin widget customization limitations:
      https://stackoverflow.com/questions/4176613/django-admin-using-a-custom-widget-for-only-one-model-field

    - Accessing model/form fields:
      https://stackoverflow.com/questions/2584141/how-to-get-django-form-field-from-model-field

    """
    minmax_fields = {}  # {'order': {'min': 1, 'max': None}}

    class Meta:
        fields = '__all__' # noqa: DJ007

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field_name, limits in self.minmax_fields.items():
            if field_name not in self.fields:
                continue

            widget = self.fields[field_name].widget
            widget.attrs = widget.attrs or {}

            min_val = limits.get('min')
            max_val = limits.get('max')

            if min_val is not None:
                widget.attrs['min'] = min_val
            if max_val is not None:
                widget.attrs['max'] = max_val

            if max_val is None and not self.instance.pk:
                model = self._meta.model
                current_max = model.objects.aggregate(
                    m=Max(field_name))['m'] or 0
                if field_name not in self.initial:
                    self.fields[field_name].initial = current_max + 1
