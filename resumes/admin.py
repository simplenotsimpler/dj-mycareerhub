from django.contrib import admin
from django.forms.models import ModelChoiceIterator

from core.utils import AdminMediaMixin, DefaultForeignKeyAdminMixin
from resumes.forms import ResumeAdminForm
from resumes.models import Resume

# MAYBE option to export in JSON Resume format?
@admin.register(Resume)
class ResumeAdmin(AdminMediaMixin,DefaultForeignKeyAdminMixin, admin.ModelAdmin):

    form = ResumeAdminForm
    list_display = ['name', 'is_public', 'created_at',
                    'updated_at', 'print_link', 'word_link']
    readonly_fields = ('created_at', 'updated_at')
    filter_horizontal = ('social_profiles', 'keywords','job_highlights', 'educations',)

    default_fk_fields = ('basics',)
    default_fk_ordering = ('id',)

    # # custom required message for basics FK field
    # def get_form(self, request, obj=None, **kwargs):
    #     form = super().get_form(request, obj, **kwargs)
    #     form.base_fields['basics'].error_messages['required'] = (
    #         'You must create a Basics entry before creating a resume.'
    #     )
    #     form.base_fields['job_highlights'].iterator = (
    #         JobHighlightByJobChoiceIterator
    #     )        
    #     return form
