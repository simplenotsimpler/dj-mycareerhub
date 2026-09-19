"""Separate file for lookup tables so easier to find"""

from django.core.validators import MinValueValidator
from django.db import models

from core.utils import TitleCaseFieldsMixin, UUIDPrimaryKeyModelMixin

"""NOTE: 
   On order field, min of 1 enforced in Django and admin UI via  MinValueValidator & MinMaxModelForm b/c PositiveIntegerField min is 0. Check constraint enforces at db level. 
  
  See https://stackoverflow.com/questions/42425933/how-do-i-set-a-default-max-and-min-value-for-an-PositiveIntegerField-django
  https://forum.djangoproject.com/t/when-i-define-a-range-control-widget-min-value-isnt-being-utilized/17276/14
"""

class ContactRelationship(UUIDPrimaryKeyModelMixin, TitleCaseFieldsMixin):
    name = models.CharField(max_length=50, unique=True)
    order = models.PositiveIntegerField(
        unique=True,
        validators=[MinValueValidator(1)]
    )
    title_case_fields = ['name']

    class Meta:
        verbose_name = 'Contact Relationship'
        verbose_name_plural = 'Contact Relationships'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(order__gte=1),
                name='contact_relationship_order_valid',
            )
        ]

    def __str__(self):
        # NOTE: admin changelist requires overriding in list_display to see title case
        return self.name.title() if self.name else ''


class EmploymentType(UUIDPrimaryKeyModelMixin, TitleCaseFieldsMixin):
    name = models.CharField(max_length=50, unique=True)
    order = models.PositiveIntegerField(
        unique=True,
        validators=[MinValueValidator(1)]
    )
    title_case_fields = ['name']

    class Meta:
        verbose_name = 'Employment Type'
        verbose_name_plural = 'Employment Types'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(order__gte=1),
                name='employment_type_order_valid',
            )
        ]        

    def __str__(self):
        # NOTE: admin changelist requires overriding in list_display to see title case
        return self.name.title() if self.name else ''


class SalaryType(UUIDPrimaryKeyModelMixin, TitleCaseFieldsMixin):
    name = models.CharField(max_length=50, unique=True)
    order = models.PositiveIntegerField(
        unique=True,
        validators=[MinValueValidator(1)]
    )
    title_case_fields = ['name']

    class Meta:
        managed = True
        verbose_name = 'Salary Type'
        verbose_name_plural = 'Salary Types'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(order__gte=1),
                name='salary_type_order_valid',
            )
        ]         

    def __str__(self):
        # NOTE: admin changelist requires overriding in list_display to see title case
        return self.name.title() if self.name else ''


class LocationType(UUIDPrimaryKeyModelMixin, TitleCaseFieldsMixin):
    name = models.CharField(max_length=50, unique=True)
    order = models.PositiveIntegerField(
        unique=True,
        validators=[MinValueValidator(1)]
    )
    title_case_fields = ['name']

    class Meta:
        verbose_name = 'Location Type'
        verbose_name_plural = 'Location Types'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(order__gte=1),
                name='location_type_order_valid',
            )
        ]         

    def __str__(self):
        # NOTE: admin changelist requires overriding in list_display to see title case
        return self.name.title() if self.name else ''
