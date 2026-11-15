from django import forms
from django.contrib.admin.widgets import FilteredSelectMultiple
from django.forms import Script
from django.forms.models import ModelChoiceIterator

from resumes.models import Resume


class JobHighlightByJobChoiceIterator(ModelChoiceIterator):
    def __iter__(self):
        grouped_highlights = (
            self.queryset.model._default_manager
            .db_manager(self.queryset.db)
            .get_highlights_grouped_by_job(sort=True)
        )

        for job, highlights in grouped_highlights.items():
            yield (
                str(job),
                [self.choice(highlight) for highlight in highlights],
            )


class JobHighlightModelMultipleChoiceField(forms.ModelMultipleChoiceField):
    iterator = JobHighlightByJobChoiceIterator


class JobHighlightFilteredSelectMultiple(FilteredSelectMultiple):
    class Media:
        js = [
            Script(
                'admin/resumes/js/job_highlights_order.js',
                defer=True,
            ),
        ]


class ResumeAdminForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['basics'].error_messages['required'] = (
            'You must create a Basics entry before creating a resume.'
        )

    class Meta:
        field_classes = {
            'job_highlights': JobHighlightModelMultipleChoiceField,
        }
        widgets = {
            'job_highlights': JobHighlightFilteredSelectMultiple(
                Resume._meta.get_field('job_highlights').verbose_name,
                False,
            ),
        }
