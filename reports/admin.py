from django.contrib import admin

from core.utils import ReadOnlyAdminMixin
from reports.models import (
    ContactListActive,
    ContactListAll,
    EducHistory,
    WorkHistoryAll,
    WorkHistoryBackgroundCheck,
    WorkHistoryRecent,
)

# https://forum.djangoproject.com/t/creating-a-base-modeladmin-for-a-project/2944

# MAYBE option to export JSON Resume like format that has complete work history and references?

class ReportsAdmin(ReadOnlyAdminMixin, admin.ModelAdmin):
    # NOTE: not sure if I want this removed when I'm listing things like Education History, etc.
    list_display_links = None

    def changelist_view(self, request, extra_context=None):
        # this works even though looks like IDE is not autosuggesting!!
        extra_context = {'title': self.model._meta.verbose_name}
        return super().changelist_view(request, extra_context=extra_context)


@admin.register(EducHistory)
class EducHistoryAdmin(ReportsAdmin):
    list_display = ['degree_field', 'institution',
                    'location', 'start_date_formatted', 'end_date_formatted', 'gpa', 'notes']

"""NOTE: explicitly specifying fields allows for each work history admin to be agile and independent from the other. """
@admin.register(WorkHistoryAll)
class WorkHistoryAllAdmin(ReportsAdmin):
    list_display = ['position', 'employer', 'employer_address',
                    'start_date_formatted', 'end_date_formatted', 'salary_from', 'salary_to', 'salary_per', 'employment_type', 'reason_for_leaving', 'okay_to_contact']


@admin.register(WorkHistoryRecent)
class WorkHistoryRecentAdmin(ReportsAdmin):
    list_display = ['position', 'employer', 'employer_address',
                    'start_date_formatted', 'end_date_formatted', 'salary_from', 'salary_to', 'salary_per', 'employment_type', 'reason_for_leaving', 'okay_to_contact']


@admin.register(WorkHistoryBackgroundCheck)
class WorkHistoryBackgroundCheckAdmin(ReportsAdmin):
    list_display = ['position', 'employer', 'employer_address',
                    'start_date_formatted', 'end_date_formatted', 'salary_from', 'salary_to', 'salary_per', 'employment_type', 'reason_for_leaving', 'okay_to_contact']


@admin.register(ContactListActive)
class ContactListActiveAdmin(ReportsAdmin):
    list_display = [
        'name', 'current_reference', 'background_check', 'phone',
        'email', 'position', 'contact_employer', 'relationship', 'known_since', 'how_long_known'
    ]


@admin.register(ContactListAll)
class ContactListAllAdmin(ReportsAdmin):
    list_display = [
        'name', 'current_reference', 'background_check', 'phone',
        'email', 'position', 'contact_employer', 'relationship', 'known_since', 'how_long_known'
    ]
