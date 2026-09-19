"""Separate file for lookup tables so easier to find"""

from django.core.validators import MinValueValidator
from django.db import models

from core.utils import UUIDPrimaryKeyModelMixin

"""NOTE: 
   On order field, min of 1 enforced in Django and admin UI via  MinValueValidator & MinMaxModelForm b/c PositiveIntegerField min is 0. Check constraint enforces at db level. 
  
  See https://stackoverflow.com/questions/42425933/how-do-i-set-a-default-max-and-min-value-for-an-PositiveIntegerField-django
  https://forum.djangoproject.com/t/when-i-define-a-range-control-widget-min-value-isnt-being-utilized/17276/14
"""

class TwitterCardType(UUIDPrimaryKeyModelMixin, models.Model):    
    # https://developer.x.com/en/docs/x-for-websites/cards/overview/abouts-cards
    name = models.CharField(max_length=25, unique=True)
    order = models.PositiveIntegerField(
        unique=True,
        validators=[MinValueValidator(1)]
    )

    class Meta:
        verbose_name = 'Twitter Card Type'
        verbose_name_plural = 'Twitter Card Types'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(order__gte=1),
                name='twitter_card_type_order_valid',
            )
        ]        

    def __str__(self):
        return self.name
