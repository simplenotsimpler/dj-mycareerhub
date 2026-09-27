from django.contrib import admin

from core.singleton import SingletonModelAdmin
from core.utils import register_current_app_models
from portfolio.forms import NavItemForm, TwitterCardTypeForm
from portfolio.models import (
  AboutHero,
  Navigation,
  NavItem,
  Portfolio,
  Quote,
  SEOConfig,
)
from portfolio.models_lookup import TwitterCardType

#TODO use AdminMediaMixin

@admin.register(SEOConfig)
class SEOConfigAdmin(SingletonModelAdmin):
  pass


@admin.register(AboutHero)
class AboutHeroAdmin(SingletonModelAdmin):
    pass


@admin.register(Quote)
class QuoteAdmin(SingletonModelAdmin):
    pass


@admin.register(TwitterCardType)
class TwitterCardTypeAdmin(admin.ModelAdmin):
    form = TwitterCardTypeForm
    list_display = ['name', 'order',]
    list_editable = ['order',]
    ordering = ('order',)

    def get_changelist_form(self, request, **kwargs):
        return TwitterCardTypeForm


@admin.register(NavItem)
class NavItemAdmin(admin.ModelAdmin):
    form = NavItemForm
    list_display = ['navigation', 'title', 'slug', 'order',]
    list_display_links = ['title',]
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['navigation', 'order',]

    def get_changelist_form(self, request, **kwargs):
        return NavItemForm


class NavItemInline(admin.TabularInline):
    model = NavItem
    extra = 0
    fields = ('title', 'slug', 'order')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('order',)


@admin.register(Navigation)
class NavigationAdmin(SingletonModelAdmin):
    inlines = [NavItemInline]


@admin.register(Portfolio)
class PortfolioAdmin(SingletonModelAdmin):
    filter_horizontal = ('social_profiles', 'keywords',)


# Call the function after registering any specific model admin class.
register_current_app_models()
