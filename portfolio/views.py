import logging

from django.shortcuts import get_object_or_404
from django.views.generic import TemplateView

from core.github import get_projects
from core.models import Keyword
from portfolio.models import Portfolio

# Set up logger
logger = logging.getLogger(__name__)


class PortfolioView(TemplateView):
    template_name = 'portfolio/portfolio.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        portfolio = get_object_or_404(Portfolio, is_active=True)
        # projects = get_projects()
        # print("projects as dictionary is", projects)
        context.update({
            'portfolio': portfolio,
            'navigation': portfolio.navigation,
            'seo': portfolio.seo_config,
            'basics': portfolio.basics,
            'show_email': portfolio.show_email,
            'about_hero': portfolio.about_hero,
            'quote': portfolio.quote,
            'projects': get_projects(),
            'skills': Keyword.group_by_skill(portfolio.keywords.all(), sort=True),
            'contact_cta': portfolio.contact_cta,
            'email': portfolio.email,
            'social_profiles': portfolio.social_profiles.all(),
        })
        return context

