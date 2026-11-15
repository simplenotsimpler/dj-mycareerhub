from django.contrib import admin

from core.singleton import SingletonModelAdmin
from core.utils import AdminMediaMixin, register_current_app_models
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


@admin.register(SEOConfig)
class SEOConfigAdmin(SingletonModelAdmin):
    pass


@admin.register(AboutHero)
class AboutHeroAdmin(AdminMediaMixin, SingletonModelAdmin):
    pass


@admin.register(Quote)
class QuoteAdmin(AdminMediaMixin, SingletonModelAdmin):
    pass


@admin.register(TwitterCardType)
class TwitterCardTypeAdmin(AdminMediaMixin, admin.ModelAdmin):
    form = TwitterCardTypeForm
    list_display = ['name', 'order',]
    list_editable = ['order',]
    ordering = ('order',)

    def get_changelist_form(self, request, **kwargs):
        return TwitterCardTypeForm


@admin.register(NavItem)
class NavItemAdmin(AdminMediaMixin,admin.ModelAdmin):
    form = NavItemForm
    list_display = ['navigation', 'title', 'slug', 'order',]
    list_display_links = ['title',]
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ['navigation', 'order',]

    def get_changelist_form(self, request, **kwargs):
        return NavItemForm


# AdminMediaMixin not applicable on inline (gets the CSS from parent)
class NavItemInline(admin.TabularInline):
    model = NavItem
    extra = 0
    fields = ('title', 'slug', 'order')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('order',)


@admin.register(Navigation)
class NavigationAdmin(AdminMediaMixin,SingletonModelAdmin):
    inlines = [NavItemInline]


@admin.register(Portfolio)
class PortfolioAdmin(AdminMediaMixin, SingletonModelAdmin):
    filter_horizontal = ('social_profiles', 'keywords',)


# Call the function after registering any specific model admin class.
register_current_app_models()
