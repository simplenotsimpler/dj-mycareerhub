from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

from core.models import Basics, BasicsEmail, BasicsSocialProfile, Keyword
from core.singleton import SingletonModel
from core.utils import UUIDPrimaryKeyModelMixin, validate_favicon
from portfolio.models_lookup import TwitterCardType

"""NOTE: 
   On order field, min of 1 enforced in Django and admin UI via  MinValueValidator & MinMaxModelForm b/c PositiveIntegerField min is 0. Check constraint enforces at db level. 
  
  See https://stackoverflow.com/questions/42425933/how-do-i-set-a-default-max-and-min-value-for-an-PositiveIntegerField-django
  https://forum.djangoproject.com/t/when-i-define-a-range-control-widget-min-value-isnt-being-utilized/17276/14
"""


class SEOConfig(UUIDPrimaryKeyModelMixin, SingletonModel):
    # NOTE: do not use meta keyword tag per https://www.seo.com/basics/glossary/meta-keywords/
    # NOTE: this is in addition to info get from Basics
    title = models.CharField(max_length=50, help_text='Title/Site Name')
    description = models.TextField(blank=True, default='')
    logo = models.ImageField(upload_to='seo/', blank=True)
    favicon = models.FileField(upload_to='seo/', blank=True,
                               help_text='sizes: 32x32, 64x64. file types: PNG. Note: .ico files need to be converted.', validators=[validate_favicon])
    og_type = models.CharField(
        # NOTE: not a lookup field due to large # of types/subtypes that can easily expand
        max_length=120, help_text='See object types in https://ogp.me/', default='website')
    og_imgurl = models.URLField(blank=True, default='')
    twitter_card_type = models.ForeignKey(
        # NOTE: this is a lookup because standardized and not as likely to change
        TwitterCardType, on_delete=models.SET_NULL, blank=True, null=True,)

    class Meta:
        verbose_name = 'SEO Config'
        verbose_name_plural = 'SEO Config'

    def __str__(self):
        return f'SEO: {self.title}'


class Quote(UUIDPrimaryKeyModelMixin, SingletonModel):
    text = models.TextField()
    author = models.CharField(max_length=125)
    cite_href = models.URLField(max_length=255, blank=True, default='')
    cite_name = models.CharField(max_length=125, blank=True, default='')
    quote_image = models.ImageField(upload_to='quote/', null=True, blank=True)
    quote_image_alt_text = models.CharField(
        max_length=20, blank=True, default='')

    class Meta:
        verbose_name = 'Quote'
        verbose_name_plural = 'Quote'

    def __str__(self):
        return f'"{self.text}" — {self.author}'


class Navigation(UUIDPrimaryKeyModelMixin, SingletonModel):
    title = models.CharField(max_length=50, default='Main Navigation')

    class Meta:
        verbose_name = 'Navigation Menu'
        verbose_name_plural = 'Navigation Menu'

    def __str__(self):
        return self.title


class NavItem(UUIDPrimaryKeyModelMixin, models.Model):
    navigation = models.ForeignKey(
        Navigation,
        on_delete=models.SET_NULL, blank=True, null=True,
        related_name='nav_items',
    )
    title = models.CharField(max_length=15, unique=True)
    # use slug not url b/c using anchor tag navigation
    slug = models.SlugField(
        max_length=10,
        unique=True,
        help_text='Auto-filled from title only on creation; editable afterward but not auto-updated.'
    )

    order = models.PositiveIntegerField(
        unique=True,
        validators=[MinValueValidator(1), MaxValueValidator(10)]
    )

    class Meta:
        ordering = ['order']
        verbose_name = 'Nav Item'
        verbose_name_plural = 'Nav Items'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(order__gte=1, order__lte=10),
                name='nav_item_order_valid',
            )
        ]

    def __str__(self):
        return self.title


class AboutHero(UUIDPrimaryKeyModelMixin, SingletonModel):
    # https://prismic.io/blog/website-hero-section
    headline = models.CharField(
        max_length=50, help_text='Can be an animated typing introduction.')
    short_description = models.TextField(max_length=250, blank=True, default='')
    cta_text = models.CharField(
        max_length=25, blank=True, default='', verbose_name='CTA text')
    cta_nav_item = models.ForeignKey(
        NavItem, on_delete=models.SET_NULL, blank=True, null=True, related_name='about_hero', verbose_name='CTA nav item')
    hero_visual = models.ImageField(upload_to='hero/', null=True, blank=True)
    hero_visual_alt_text = models.CharField(
        max_length=20, blank=True, default='')

    class Meta:
        verbose_name = 'About Hero'
        verbose_name_plural = 'About Hero'

    def __str__(self):
        return self.headline


class Portfolio(UUIDPrimaryKeyModelMixin, SingletonModel):
    is_active = models.BooleanField(
        verbose_name='Portfolio is active?', default=False)
    navigation = models.OneToOneField(
        Navigation,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='portfolio'
    )
    seo_config = models.OneToOneField(
        SEOConfig, on_delete=models.SET_NULL, null=True,  related_name='portfolio', )
    # basics is just in case want to add public display name, etc.
    basics = models.OneToOneField(
        Basics, on_delete=models.SET_NULL, null=True, related_name='portfolio', )
    show_email = models.BooleanField(
        verbose_name='Show email?', default=False, help_text='Hidden by default to minimize spam.')
    email = models.ForeignKey(
        BasicsEmail,
        on_delete=models.SET_NULL,
        null=True,
        related_name='portfolio'
    )
    social_profiles = models.ManyToManyField(
        BasicsSocialProfile,
        blank=True,
        related_name='portfolio'
    )
    about_hero = models.OneToOneField(
        AboutHero, on_delete=models.SET_NULL, null=True, related_name='portfolio', )
    quote = models.OneToOneField(
        Quote, on_delete=models.SET_NULL, null=True, related_name='portfolio')
    # skills pulled in via keywords
    keywords = models.ManyToManyField(
        Keyword,
        blank=True,
        related_name='portfolio'
    )
    contact_cta = models.TextField(blank=True,default='')

    notes = models.TextField(blank=True, default='', max_length=750)

    class Meta:
        verbose_name = 'Portfolio'
        verbose_name_plural = 'Portfolio'

    def __str__(self):
        return f"Portfolio {self.pk or 'New'}"


class ContactSubmission(UUIDPrimaryKeyModelMixin, models.Model):
    # Optional: used only for traditional server deployments.
    name = models.CharField(max_length=125)
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True, default='')
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} – {self.email}'
