from urllib.parse import quote as urlquote

from django.contrib import admin, messages
from django.db import models
from django.http import HttpResponseRedirect
from django.urls import path, reverse
from django.utils.html import format_html


class SingletonModel(models.Model):
    """
    UUID-safe singleton base model.

    Guarantees that at most one instance of the model exists.
    Does NOT rely on any specific primary key value.
    """

    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        self.__class__.objects.exclude(pk=self.pk).delete()
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        # Prevent deletion
        pass

    @classmethod
    def load(cls):
        """
        Return the singleton instance, creating it if necessary.
        """
        obj, _ = cls.objects.get_or_create()
        return obj

    @classmethod
    def get_field_value(cls, field_name, default_value=None):
        obj = cls.load()
        return getattr(obj, field_name, default_value)


class SingletonModelAdmin(admin.ModelAdmin):
    """
    UUID-safe singleton admin.

    - No add/delete
    - No list view
    - Root URL redirects to the singleton instance
    - change_view / history_view never trust object_id
    - Optional skip_object_list_page support for custom admin templates
    """

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def get_urls(self):
        urls = super().get_urls()

        app_label = self.model._meta.app_label
        model_name = self.model._meta.model_name

        custom_urls = [
            path(
                '',
                self.admin_site.admin_view(self.redirect_to_singleton),
                name=f'{app_label}_{model_name}_changelist',
            ),
            path(
                'history/',
                self.admin_site.admin_view(self.redirect_to_history),
                name=f'{app_label}_{model_name}_history_root',
            ),
        ]

        return custom_urls + urls

    def redirect_to_singleton(self, request):
        obj = self.model.load()
        return HttpResponseRedirect(
            reverse(
                f'admin:{self.model._meta.app_label}_{self.model._meta.model_name}_change',
                args=[obj.pk],
            )
        )

    def redirect_to_history(self, request):
        obj = self.model.load()
        return HttpResponseRedirect(
            reverse(
                f'admin:{self.model._meta.app_label}_{self.model._meta.model_name}_history',
                args=[obj.pk],
            )
        )

    def change_view(self, request, object_id=None, form_url='', extra_context=None):
        if extra_context is None:
            extra_context = {}
        extra_context['skip_object_list_page'] = True

        obj = self.model.load()
        return super().change_view(
            request,
            str(obj.pk),
            form_url,
            extra_context,
        )

    def history_view(self, request, object_id=None, extra_context=None):
        if extra_context is None:
            extra_context = {}
        extra_context['skip_object_list_page'] = True

        obj = self.model.load()
        return super().history_view(
            request,
            str(obj.pk),
            extra_context,
        )

    def response_change(self, request, obj):
        msg = format_html(
            'The {name} “{obj}” was changed successfully.',
            name=self.opts.verbose_name,
            obj=format_html('<a href="{}">{}</a>',
                            urlquote(request.path), obj),
        )

        if '_continue' in request.POST:
            msg += format_html(' You may edit it again below.')
            self.message_user(request, msg, messages.SUCCESS)
            return HttpResponseRedirect(request.path)

        self.message_user(request, msg, messages.SUCCESS)
        return HttpResponseRedirect(
            reverse('admin:index', current_app=self.admin_site.name)
        )
