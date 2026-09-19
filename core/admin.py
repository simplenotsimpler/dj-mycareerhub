from django.contrib import admin
from django.utils.safestring import mark_safe
from rangefilter.filters import (
    DateRangeQuickSelectListFilterBuilder,
)

from core.forms import (
    ContactRelationshipForm,
    EmploymentTypeForm,
    LocationTypeForm,
    SalaryTypeForm,
)
from core.models import (
    Basics,
    Contact,
    Education,
    Highlight,
    Job,
    Keyword,
    OrgAddress,
    Organization,
    Skill,
)
from core.models_lookup import (
    ContactRelationship,
    EmploymentType,
    LocationType,
    SalaryType,
)
from core.singleton import SingletonModelAdmin
from core.utils import (
    AdminMediaMixin,
    DefaultForeignKeyAdminMixin,
    FormOverridesMixin,
    ListDisplayMixin,
    register_current_app_models,
)

# NOTE: for import/export: use Django dumpdata/loaddata or via database
# NOTE: mixin before the ModelAdmin


@admin.register(Basics)
class BasicsAdmin(SingletonModelAdmin):
    pass


class HighlightInline(FormOverridesMixin, admin.TabularInline):
    model = Highlight
    extra = 0


class KeywordInline(FormOverridesMixin, admin.TabularInline):
    model = Keyword
    extra = 0


class OrgAddressesInline(FormOverridesMixin, admin.TabularInline):
    model = OrgAddress
    extra = 0


@admin.register(OrgAddress)
class OrgAddress(FormOverridesMixin, admin.ModelAdmin):
    """Useful when importing historical data that need to manually connect."""
    list_display = ['org', 'address', 'is_closed', 'notes']
    list_display_links = ['org', 'address', 'is_closed', 'notes']


@admin.register(ContactRelationship)
class ContactRelationshipAdmin(admin.ModelAdmin):
    form = ContactRelationshipForm
    list_display = ['name', 'order',]
    list_editable = ['order',]
    ordering = ('order',)

    def get_changelist_form(self, request, **kwargs):
        return ContactRelationshipForm


@admin.register(EmploymentType)
class EmploymentTypeAdmin(admin.ModelAdmin):
    form = EmploymentTypeForm
    list_display = ['name', 'order',]
    list_editable = ['order',]
    ordering = ('order',)

    def get_changelist_form(self, request, **kwargs):
        return EmploymentTypeForm


@admin.register(SalaryType)
class SalaryTypeAdmin(admin.ModelAdmin):
    form = SalaryTypeForm
    list_display = ['name', 'order',]
    list_editable = ['order',]
    ordering = ('order',)

    def get_changelist_form(self, request, **kwargs):
        return SalaryTypeForm


@admin.register(LocationType)
class LocationTypeAdmin(admin.ModelAdmin):
    form = LocationTypeForm
    list_display = ['name', 'order',]
    list_editable = ['order',]
    ordering = ('order',)

    def get_changelist_form(self, request, **kwargs):
        return LocationTypeForm


@admin.register(Contact)
class ContactAdmin(FormOverridesMixin, AdminMediaMixin, ListDisplayMixin, DefaultForeignKeyAdminMixin, admin.ModelAdmin):
    # NOTE: unable to filter by properties since builds a SQL query. see https://forum.djangoproject.com/t/django-filter-can-it-handle-property-attributes/13808
    search_fields = ['name']
    list_filter = ['current_reference', 'background_check']
    default_fk_fields = ('relationship',)
    default_fk_ordering = ('order',)
    readonly_fields = ('contact_employer', 'known_from',)

    fieldsets = (
        ('General info', {
            'fields': (
                ('name', 'known_since'),
                ('relationship', 'relationship_is_former'),
                ('known_from'),
                ('known_from_address'),
                ('current_reference', 'background_check',
                 'is_retired', 'is_deceased'),
            ),
        }),
        ('Details', {
            'fields': (
                ('position'),
                ('contact_employer'),
                ('contact_employer_address'),
                ('phone', 'fax'),
                ('email', 'linkedin', 'website'),
                ('notes')
            )
        })
    )


@admin.register(Organization)
class OrgAdmin(FormOverridesMixin, admin.ModelAdmin):
    inlines = [OrgAddressesInline]

    def get_addresses(self, obj):
        # display each address on separate line
        org_addresses = mark_safe('<br> '.join([
            str(orgaddress) for orgaddress in obj.org_addresses.all()
        ]))
        return org_addresses

    get_addresses.short_description = 'Addresses'

    list_display = ['name', 'short_name', 'website',
                    'get_addresses', 'notes']
    list_display_links = ['name', 'short_name',
                          'website', 'get_addresses', 'notes']


@admin.register(Skill)
class SkillAdmin(FormOverridesMixin, admin.ModelAdmin):
    # This just works - keywords are automatically filtered
    inlines = [KeywordInline]

    def get_keywords(self, obj):
        return ', '.join([
            keyword.name for keyword in obj.keywords.all()
        ])
    get_keywords.short_description = 'Keywords'

    list_display = ['name', 'get_keywords']
    list_display_links = ['name', 'get_keywords']


@admin.register(Job)
class JobAdmin(FormOverridesMixin, AdminMediaMixin, ListDisplayMixin, DefaultForeignKeyAdminMixin, admin.ModelAdmin):

    search_fields = ['position', 'employer_address__org__name']
    list_filter = [('start_date', DateRangeQuickSelectListFilterBuilder()),
                   ('end_date', DateRangeQuickSelectListFilterBuilder())]
    readonly_fields = ('employer', 'client')
    default_fk_fields = ('salary_per',
                         'location_type',
                         'employment_type',)
    default_fk_ordering = ('order',)
    fieldsets = (
        ('WHAT YOU DID', {
            'fields': (
                ('position', 'position_supplement'),
                ('summary'),
            ),
        }),
        ('WHEN YOU DID IT', {
            'fields': (
                ('start_date', 'end_date', 'is_current'),
            ),
        }),
        ('WHO YOU DID IT FOR', {
            'fields': (
                ('employer',),
                ('employer_division', 'employer_department'), ('employer_address'),
                ('client', 'okay_show_client'),
                ('client_division', 'client_department'), ('client_address'),
                ('site_address', 'okay_show_site'),
            )
        }),
        ('OTHER DETAILS', {
            'fields': (
                ('salary_from', 'salary_to', 'salary_per'),
                ('location_type', 'employment_type'),
                ('reason_for_leaving', 'okay_to_contact'),
                ('notes')
            ),
        }),
    )

    inlines = [HighlightInline]

    # def get_list_display(self, request):
    """NOTE: overriding this breaks the search_fields on foreign keys. see SaeX Jul 6, 2024 at 20:07 response in https://stackoverflow.com/questions/76406530/i-am-getting-this-error-django-core-exceptions-fielderror-unsupported-lookup-i
    """
    #     # remove summary from list because it can be too big
    #     list_display = super(JobAdmin, self).get_list_display(request)
    #     filtered_list_display = [
    #         field_name for field_name in list_display if field_name != 'summary']
    #     return filtered_list_display


@admin.register(Education)
class EducationAdmin(FormOverridesMixin, AdminMediaMixin, ListDisplayMixin, admin.ModelAdmin):
    readonly_fields = ('institution',)
    fieldsets = (
        (None, {
            'fields': (
                ('institution'),
                ('institution_address'),
                ('degree', 'courses_only'),
                ('field_of_study', 'concentration_minor'),
                ('start_date', 'end_date', 'is_current'),
                ('score', 'field_of_study_score', 'scale'),
                ('awards'),
                ('notes')
            ),
        }),
    )


# Call the function after registering any specific model admin class.
register_current_app_models()
