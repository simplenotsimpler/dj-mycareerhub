from collections import defaultdict
from datetime import date

from dateutil.relativedelta import relativedelta
from django.db import models
from django.db.models.functions import Lower
from djmoney.models.fields import MoneyField
from phonenumber_field.modelfields import PhoneNumberField

from core.models_lookup import EmploymentType, LocationType, SalaryType
from core.singleton import SingletonModel
from core.utils import (
    FormatDatesMixin,
    UUIDPrimaryKeyModelMixin,
    get_sort_order,
)

# NOTE: on_delete only set in db for CASCADE, not other options
# See https://docs.djangoproject.com/en/5.2/ref/models/fields/#django.db.models.ForeignKey
# See https://code.djangoproject.com/ticket/21961


"""NOTE: Often address_line_1 missing in old jobs. 
Not necessarily required for background checks, e.g. https://help.dayforce.com/r/documents/Dayforce-Web-Services-Introduction-Guide/Response-Body-Schema-Description"""

# NOTE: use model name not quoted version on FKs because faster. See ttps://stackoverflow.com/questions/4708940/django-why-are-quotes-around-the-model-in-a-foreignkey-definition

# phone number fields stored in E.164 format - see https://django-phonenumber-field.readthedocs.io/en/stable/reference.html#settings

# constant used in multiple places. explicitly listed so that other fields not automatically added where reused. listed at the module level so can be accessed in Meta later.
_ADDRESS_FIELDS = (
    'address_line_1',
    'address_line_2',
    'address_line_3',
    'city',
    'region',
    'country_code',
    'postal_code',
)


class Address(UUIDPrimaryKeyModelMixin):

    # Updated model to use default="" instead of null=True for CharFields b/c NULL values are not equal in UNIQUE constraints: https://docs.djangoproject.com/en/stable/ref/models/fields/#null

    # short_note used as FYI so can quickly identify location
    short_note = models.CharField(max_length=50, blank=True, default='')
    address_line_1 = models.CharField(max_length=50, blank=True, default='')
    address_line_2 = models.CharField(max_length=50, blank=True, default='')
    address_line_3 = models.CharField(max_length=50, blank=True, default='')
    city = models.CharField(max_length=50, blank=True, default='')
    region = models.CharField(
        max_length=50, help_text='State in the U.S.')
    country_code = models.CharField(
        max_length=50, blank=True, default='US', help_text='Your country, e.g. US or USA')
    postal_code = models.CharField(
        max_length=50, blank=True, default='', help_text='ZIP in the U.S.')

    class Meta:
        verbose_name = 'Address'
        verbose_name_plural = 'Addresses'
        ordering = ['address_line_1']
        constraints = [
            models.UniqueConstraint(
                fields=_ADDRESS_FIELDS, name='unique_address')
        ]

    def __str__(self):
        """
        Returns the full address with the None values excluded.        
        This is used as an FYI in the Core admin.
        Note: this is not formatted as a mailing address.
        """
        # https://forum.djangoproject.com/t/how-to-iterate-over-list-of-fields-and-display-verbose-name-and-value-in-html-template/22061/10
        # https://stackoverflow.com/questions/3752240/join-string-and-none-string-using-optional-delimiter
        # https://stackoverflow.com/questions/67124965/django-how-do-i-exclude-related-fields-when-using-meta-get-fields

        address_parts = [getattr(self, field)
                         for field in _ADDRESS_FIELDS]
        return ' | '.join(filter(None, [self.short_note, *address_parts]))

    @property
    def city_region(self):
        return f'{f'{self.city}, {self.region}' if self.city else f'{self.region}'}'

class HighlightsWithJobManager(models.Manager):
    """
      Provides reusable queries for job-associated highlights across apps, including potential future portfolio functionality.
    """    
    def get_queryset(self):
        return (
            super().get_queryset()
            .filter(job__isnull=False)
            .select_related('job')
        )

    def get_highlights_grouped_by_job(self, *, sort=False):
        highlights = self.get_queryset()

        if sort:
            highlights = highlights.order_by(
                '-job__start_date',
                Lower('job__position'),
                Lower('highlight_text'),
            )

        job_highlights = defaultdict(list)

        for highlight in highlights:
            job_highlights[highlight.job].append(highlight)

        return dict(job_highlights)

class Highlight(UUIDPrimaryKeyModelMixin):
    objects = models.Manager()
    highlights_with_job = HighlightsWithJobManager()    
    highlight_text = models.TextField(
        blank=True, default='', max_length=275, verbose_name='Highlight')
    job = models.ForeignKey(
        'Job', on_delete=models.SET_NULL, blank=True, null=True, related_name='highlights')
    is_duty = models.BooleanField(verbose_name='Is duty?', default=False)
    notes = models.TextField(blank=True, default='')

    class Meta:
        verbose_name = 'Highlight'
        verbose_name_plural = 'Highlights'

    def __str__(self):
        return self.highlight_text


class Organization(UUIDPrimaryKeyModelMixin):
    name = models.CharField(max_length=100, unique=True)
    short_name = models.CharField(max_length=50, blank=True, default='')
    website = models.CharField(max_length=255, blank=True, default='')
    notes = models.TextField(blank=True, default='')
    addresses = models.ManyToManyField(
        Address, through='OrgAddress', blank=True, related_name='org_addresses')

    class Meta:
        verbose_name = 'Organization'
        verbose_name_plural = 'Organizations'
        ordering = [Lower('name')]

    def __str__(self):
        return self.name


class OrgAddress(UUIDPrimaryKeyModelMixin):
    org = models.ForeignKey(
        Organization,
        on_delete=models.CASCADE,
        related_name='org_addresses'
    )
    address = models.ForeignKey(
        Address,
        on_delete=models.PROTECT
    )
    is_closed = models.BooleanField(
        verbose_name='Is closed?', default=False)
    notes = models.TextField(blank=True, default='', max_length=275)

    class Meta:
        managed = True
        verbose_name = 'Organization Address'
        verbose_name_plural = 'Organization Addresses'
        ordering = [Lower('org__name')]
        constraints = [
            models.UniqueConstraint(
                fields=['org', 'address'], name='unique_orgaddress')
        ]

    def __str__(self):

        return ' | '.join(filter(None, [
            'CLOSED' if self.is_closed else None,
            self.org.name if self.org else None,
            # NOTE: address includes the address.short_note
            str(self.address) if self.address else None,
        ]))


class Contact(UUIDPrimaryKeyModelMixin):
    current_reference = models.BooleanField(
        verbose_name='Current reference?', default=False)
    background_check = models.BooleanField(
        verbose_name='For background check?', default=False)
    is_retired = models.BooleanField(
        verbose_name='Is the contact retired?', default=False)
    is_deceased = models.BooleanField(
        verbose_name='Is the contact deceased?', default=False)
    name = models.CharField(max_length=125)
    position = models.CharField(blank=True, default='', max_length=125)
    contact_employer_address = models.ForeignKey(
        OrgAddress,
        on_delete=models.PROTECT,
        blank=True,
        null=True,
        verbose_name='Employer Address of Contact',
    )
    phone = PhoneNumberField(
        blank=True, default='', help_text='Stored in E.164 format for international compatibility.')
    fax = PhoneNumberField(
        blank=True, default='', help_text='Stored in E.164 format for international compatibility.')
    email = models.EmailField(blank=True, default='', max_length=254)
    linkedin = models.URLField(
        blank=True, default='', verbose_name='LinkedIn URL', max_length=255)
    website = models.URLField(
        blank=True, default='', verbose_name='Website', max_length=255)
    known_since = models.DateField(default=None, blank=True, null=True)
    known_from_address = models.ForeignKey(
        OrgAddress,
        on_delete=models.PROTECT,
        related_name='contact_known_from_address_set',
        blank=True,
        null=True,
        verbose_name='Where met?'
    )

    relationship = models.ForeignKey(
        'ContactRelationship', on_delete=models.SET_NULL, blank=True, null=True)
    relationship_is_former = models.BooleanField(
        verbose_name='Former relationship?', default=False)
    notes = models.TextField(blank=True, default='', max_length=275)

    class Meta:
        verbose_name = 'Contact'
        verbose_name_plural = 'Contacts'
        ordering = ['-current_reference', 'name']

    def __str__(self):
        return self.name

    @property
    def phone_national(self):
        return self.phone.as_national if self.phone else ''

    @property
    def fax_national(self):
        return self.fax.as_national if self.fax else ''

    @property
    def contact_employer(self):
        # conditional return since employer address is optional
        if self.contact_employer_address:
            return self.contact_employer_address.org
        return None

    @property
    def known_from(self):
        # conditional return since known from address is optional
        if self.known_from_address:
            return self.known_from_address.org
        return None

    @property
    def how_long_known(self):
        duration = relativedelta(date.today(), self.known_since)  # noqa: DTZ011
        # {duration.years} Years {duration.months} months {duration.days} days
        output = f'{duration.years} Years'
        return output


class Education(UUIDPrimaryKeyModelMixin, FormatDatesMixin):
    institution_address = models.ForeignKey(
        OrgAddress,
        on_delete=models.PROTECT,
        verbose_name='Institution Address',
    )

    degree = models.CharField(
        max_length=125, help_text='If courses only, include degree you were pursuing at the time.')
    courses_only = models.BooleanField(
        verbose_name='Courses only?', default=False)
    field_of_study = models.CharField(max_length=125)
    concentration_minor = models.CharField(
        blank=True, default='', max_length=125, verbose_name='Concentration or Minor')
    start_date = models.DateField()
    end_date = models.DateField(default=None, blank=True, null=True)
    is_current = models.BooleanField(
        verbose_name='Currently attend here', default=False
    )
    score = models.FloatField(blank=True, null=True)
    field_of_study_score = models.FloatField(blank=True, null=True)
    scale = models.FloatField(blank=True, null=True, default=4.0)
    awards = models.TextField(blank=True, default='', max_length=275)
    notes = models.TextField(blank=True, default='', max_length=275)

    class Meta:
        verbose_name = 'Education'
        verbose_name_plural = 'Education'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(end_date__gte=models.F('start_date')),
                name='check_start_date_educ',
                violation_error_message='End date must be after start date',
            ),
        ]

        ordering = [*get_sort_order()]

    def __str__(self):
        return f'{self.degree} - {self.field_of_study} - {self.institution}'

    @property
    def location(self):
        # encapsulate this return so can easily display in reports admin, etc.
        return self.institution_address.address.city_region

    @property
    def institution(self):
        return self.institution_address.org

    @property
    def gpa(self):
        if self.score is None:
            return 'MISSING'

        if self.scale is not None:
            return f'{self.score} / {self.scale}'

        return f'{self.score}'

    @property
    def degree_field(self):
        return f'{self.degree}, {self.field_of_study}'


class JobManager(models.Manager):
    def get_queryset(self):
        return (
            super().get_queryset()
            .select_related(
                'employer_address',
                'client_address',
                'site_address',
                'employment_type',
                'salary_per',
                'location_type',
            )
            .prefetch_related('highlights')
        )


class Job(UUIDPrimaryKeyModelMixin, FormatDatesMixin):
  # NOTE: reordering fields here does not change order in the db
  # No migration needed but does update the admin order
    objects = JobManager()
    position = models.CharField(
        max_length=125, help_text='Official position title')
    position_supplement = models.CharField(
        blank=True, default='', max_length=125, help_text='Used when official position title not clear')
    # summary per JSONResume summary
    summary = models.TextField(blank=True, default='', max_length=275)

    # Canonical references
    employer_address = models.ForeignKey(
        OrgAddress,
        models.PROTECT,
        related_name='job_employer_address',
        verbose_name='Employer Address')

    client_address = models.ForeignKey(
        OrgAddress,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='client_address',
        verbose_name='Client Address'
    )

    site_address = models.ForeignKey(
        OrgAddress,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='site_address',
        verbose_name='Site Address (if different than employer or client)'
    )

    # Supplemental metadata
    okay_show_client = models.BooleanField(
        verbose_name='Okay to show client?', default=False, help_text='Only show if no confidentiality agreement')
    okay_show_site = models.BooleanField(
        verbose_name='Okay to show site?', default=False, help_text='Only show if no confidentiality agreement')

    employer_division = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )
    employer_department = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    client_division = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )
    client_department = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    employment_type = models.ForeignKey(
        EmploymentType,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='job_emptype'
    )
    start_date = models.DateField()
    end_date = models.DateField(default=None, blank=True, null=True)
    is_current = models.BooleanField(
        verbose_name='I currently work here', default=False
    )

    salary_from = MoneyField(
        max_digits=14, decimal_places=2, default_currency='USD', blank=True, null=True
    )
    salary_to = MoneyField(
        max_digits=14, decimal_places=2, default_currency='USD', blank=True, null=True
    )

    salary_per = models.ForeignKey(
        SalaryType,
        on_delete=models.SET_NULL,
        blank=True,
        null=True
    )

    location_type = models.ForeignKey(
        LocationType,
        on_delete=models.SET_NULL,
        blank=True,
        null=True
    )
    reason_for_leaving = models.CharField(
        blank=True, default='', max_length=125)
    okay_to_contact = models.BooleanField(
        verbose_name='Okay to contact?', default=False)

    notes = models.TextField(blank=True, default='', max_length=275)

    class Meta:
        managed = True
        verbose_name = 'Job'
        verbose_name_plural = 'Jobs'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(end_date__gte=models.F('start_date')),
                name='check_start_date',
                violation_error_message='End date must be after start date',
            ),
        ]
        # This works, unpack into the list. Displays correctly in admin & work history
        # NOTE: was unable to get a mixin version of this to work
        ordering = [*get_sort_order()]

    def __str__(self):
        return f'{self.position} | {self.employer} | {self.start_date_formatted} - {self.end_date_formatted}'

    @property
    def employer(self):
        return self.employer_address.org

    @property
    def client(self):
        if self.client_address:
            return self.client_address.org
        return None

    @property
    def site(self):
        if self.site_address:
            return self.site_address.org
        return None

    @property
    def emp_location(self):
        # encapsulate this return so can easily display in reports admin, etc.
        return self.employer_address.address.city_region

    @property
    def client_location(self):
        # encapsulate this return so can easily display in reports admin, etc.
        if self.client_address:
            return self.client_address.address.city_region
        return None

    @property
    def site_location(self):
        # encapsulate this return so can easily display in reports admin, etc.
        if self.site_address:
            return self.site_address.address.city_region
        return None


class Basics(UUIDPrimaryKeyModelMixin, SingletonModel):
    # NOTE: this is called Basics to align with JSON Resume standard
    # Email is split out to allow for separate email addresses for resume vs portfolio, etc.
    name = models.CharField(blank=True, default='', max_length=125)
    public_display_name = models.CharField(
        blank=True, default='', max_length=125)
    website = models.URLField(blank=True, default='', max_length=255)
    address = models.ForeignKey(
        Address, on_delete=models.SET_NULL, blank=True, null=True)
    phone = PhoneNumberField(
        blank=True, default='', help_text='Stored in E.164 format for international compatibility.')

    class Meta:
        managed = True
        verbose_name = 'Basics'
        verbose_name_plural = 'Basics'

    def __str__(self):
        if self.name:
            return self.name
        else:
            return 'New'

    @property
    def phone_national(self):
        return self.phone.as_national if self.phone else ''


class Skill(UUIDPrimaryKeyModelMixin):
    name = models.CharField(max_length=125)

    # NOTE: added keywords here since the admin is using inlines and edits both
    class Meta:
        verbose_name = 'Skills with keywords'
        verbose_name_plural = 'Skills with keywords'
        ordering = [Lower('name')]
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                name='unique_skill_name',
            ),
        ]

    def __str__(self):
        return self.name


class Keyword(UUIDPrimaryKeyModelMixin):
    name = models.CharField(max_length=50)
    skill = models.ForeignKey(
        Skill, on_delete=models.PROTECT, related_name='keywords')

    class Meta:
        verbose_name = 'Skill Keyword'
        verbose_name_plural = 'Skill Keywords'
        ordering = [Lower('name')]
        constraints = [
            models.UniqueConstraint(
                Lower('name'),
                'skill',
                name='unique_skill_keyword',
            ),
        ]

    def __str__(self):
        return f'{self.skill} - {self.name}'

    @classmethod
    def group_by_skill(cls, keywords_queryset, *, sort=False):
        skill_keywords = defaultdict(list)

        # Only include keywords that are linked to a skill, and order
        keywords = (
            keywords_queryset
            .filter(skill__isnull=False)
            .select_related('skill')
        )

        if sort:
            keywords = keywords.order_by(Lower('skill__name'), Lower('name'))

        for keyword in keywords:
            skill_keywords[keyword.skill.name].append(keyword.name)

        # for keyword in keywords_queryset.filter(skill__isnull=False).select_related('skill'):
        #     skill_keywords[keyword.skill.name].append(keyword.name)

        # Convert defaultdict to a regular dictionary and return
        return dict(skill_keywords)


class BasicsEmail(UUIDPrimaryKeyModelMixin):
    basics = models.ForeignKey(
        Basics, on_delete=models.SET_NULL, blank=True, null=True, related_name='basics_emails')
    email = models.EmailField(blank=True, max_length=254, default='')
    notes = models.TextField(blank=True, max_length=275, default='')

    class Meta:
        verbose_name = 'Basics Email'
        verbose_name_plural = ' Basics Emails'
        ordering = ['email']

    def __str__(self):
        return f'{self.email.lower()}'


class BasicsSocialProfile(UUIDPrimaryKeyModelMixin):
    """
      -- Field names parallel to JSON Resume profiles node.
      -- Split for easier parsing to resume and portfolio.
    """
    basics = models.ForeignKey(
        Basics, on_delete=models.SET_NULL, blank=True, null=True, related_name='basics_socials')
    network = models.CharField(max_length=50, blank=True, default='')
    username = models.CharField(max_length=50, blank=True, default='')
    url = models.CharField(max_length=255, unique=True)

    class Meta:
        verbose_name = 'Basics Social Profile'
        verbose_name_plural = ' Basics Social Profiles'
        ordering = ['network']

    def __str__(self):
        return f'{self.network} - {self.username}'
