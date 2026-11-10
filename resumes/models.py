from django.db import models
from django.urls import reverse
from django.utils.html import format_html

from core.models import (
    Basics,
    BasicsEmail,
    BasicsSocialProfile,
    Education,
    Highlight,
    Job,
    Keyword,
)
from core.utils import UUIDPrimaryKeyModelMixin

#TODO clean up docstring - has changed enough that originally would be confusing.
"""
  NOTE: models originally developed in the dj-mch-test-resume repo
"""

class JobHighlight(Highlight):
    class Meta:
        proxy = True
        default_manager_name = 'highlights_with_job'

class Resume(UUIDPrimaryKeyModelMixin, models.Model):
    name = models.CharField(max_length=125, unique=True,
                            verbose_name='Resume name')
    target_position = models.CharField(max_length=125)
    show_target_position = models.BooleanField(default=False)
    professional_profile = models.TextField(
        max_length=750, blank=True, default='', help_text='Keep concise: 50-100 words recommended, 125 words max.')
    is_public = models.BooleanField(default=False)
    """
      NOTE: 
      -- custom error message for basics required is set in admin. 
      -- https://forum.djangoproject.com/t/override-error-messages-in-model-field-declaration/23955?utm_source=chatgpt.com
    """

    basics = models.ForeignKey(
        Basics, on_delete=models.SET_NULL, null=True, related_name='resumes')
    email = models.ForeignKey(
        BasicsEmail,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )
    # NOTE: M2M do not allow for null=True due to intermediary tables storing rows when items exist
    social_profiles = models.ManyToManyField(
        BasicsSocialProfile,
        blank=True
    )
    # skills pulled in via keywords
    keywords = models.ManyToManyField(
        Keyword,
        blank=True,
        verbose_name='Skills - Keywords',
        help_text='Associated skills are included automatically.',            
    )

    job_highlights = models.ManyToManyField(
        JobHighlight,
        blank=True,
        verbose_name='Job - Highlights',
        help_text='Associated jobs are included automatically.',        
    )
    educations = models.ManyToManyField(
        Education,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name or f'Resume {self.pk}'

    # https://www.abidibo.net/blog/2015/01/21/add-links-django-admin-changelist-view/

    def print_link(self):
        return format_html(
            '<a href="{}" target="blank">Print view</a>',
            reverse('resume_detail', args=[self.id]),
        )
    print_link.short_description = 'Print view'

    def word_link(self):
        return format_html(
            '<a href="{}" target="blank">Word doc</a>',
            reverse('get_word_with_pk', args=[self.id]),
        )
    word_link.short_description = 'Word doc'
