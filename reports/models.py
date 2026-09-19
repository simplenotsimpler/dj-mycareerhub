from datetime import date

from django.db import models
from django.db.models import Q

from core.models import Contact, Education, Job

# https://micropyramid.com/blog/overriding-django-model-behaviour-with-proxy-model/
# https://www.youtube.com/watch?v=KF2p-LQjZZ4

# NOTE: sorting taken care of in core/models.py


class EducHistory(Education):
    class Meta:
        proxy = True
        verbose_name = 'Education History'
        verbose_name_plural = 'Education History'

    class EducHistoryReportManager(models.Manager):
        def get_queryset(self) -> models.QuerySet:
            return super().get_queryset().exclude(courses_only=True)

    objects = EducHistoryReportManager()


class WorkHistoryAll(Job):
    class Meta:
        proxy = True
        verbose_name = 'Work History - All'
        verbose_name_plural = 'Work History - All'


class WorkHistoryRecentManager(models.Manager):
    def get_queryset(self) -> models.QuerySet:
        # show only within the last 10 calendar years
        cutoff = date(date.today().year - 10, 1, 1) #noqa: DTZ011
        return super().get_queryset().filter(start_date__gte=cutoff)


class WorkHistoryRecent(Job):
    class Meta:
        proxy = True
        verbose_name = 'Work History - Recent'
        verbose_name_plural = 'Work History - Recent'

    objects = WorkHistoryRecentManager()


class WorkHistoryBackgroundCheck(Job):
    """Recent work history with client and site details redacted in the report (see template)."""
    class Meta:
        proxy = True
        verbose_name = 'Work History - Background Check'
        verbose_name_plural = 'Work History - Background Check'

    objects = WorkHistoryRecentManager()


class ContactListAll(Contact):
    # all contacts - both active and inactive
    class Meta:
        proxy = True
        verbose_name = 'Contact List - All'
        verbose_name_plural = 'Contact List - All'


class ContactListActive(Contact):
    # active contacts - still reference or background check contacts
    class Meta:
        proxy = True
        verbose_name = 'Contact List - Active'
        verbose_name_plural = 'Contact List - Active'

    class ContactListReportManager(models.Manager):
        def get_queryset(self) -> models.QuerySet:
            return super().get_queryset().filter(Q(current_reference=True) | Q(background_check=True))

    objects = ContactListReportManager()
