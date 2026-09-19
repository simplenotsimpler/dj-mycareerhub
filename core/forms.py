
from core.models_lookup import (
    ContactRelationship,
    EmploymentType,
    LocationType,
    SalaryType,
)
from core.utils import MinMaxModelForm


class ContactRelationshipForm(MinMaxModelForm):
    minmax_fields = {
        'order': {'min': 1, 'max': None},
    }

    class Meta(MinMaxModelForm.Meta):
        model = ContactRelationship


class EmploymentTypeForm(MinMaxModelForm):
    minmax_fields = {
        'order': {'min': 1, 'max': None},
    }

    class Meta(MinMaxModelForm.Meta):
        model = EmploymentType


class SalaryTypeForm(MinMaxModelForm):
    minmax_fields = {
        'order': {'min': 1, 'max': None},
    }

    class Meta(MinMaxModelForm.Meta):
        model = SalaryType

class LocationTypeForm(MinMaxModelForm):
    minmax_fields = {
        'order': {'min': 1, 'max': None},
    }

    class Meta(MinMaxModelForm.Meta):
        model = LocationType
