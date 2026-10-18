from core.utils import MinMaxModelForm
from portfolio.models import NavItem
from portfolio.models_lookup import TwitterCardType


class TwitterCardTypeForm(MinMaxModelForm):
    minmax_fields = {
        'order': {'min': 1, 'max': None},
    }

    class Meta(MinMaxModelForm.Meta):
        model = TwitterCardType


class NavItemForm(MinMaxModelForm):
    minmax_fields = {
        'order': {'min': 1, 'max': 10},
    }

    class Meta(MinMaxModelForm.Meta):
        model = NavItem
