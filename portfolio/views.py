import logging

from django.conf import settings
from django.shortcuts import get_object_or_404
from django.views.generic import TemplateView

from core.github import get_projects
from core.models import Keyword
from portfolio.models import Portfolio

# Contact form imports
# from django.contrib import messages
# from django.core.mail import EmailMessage
# from django.shortcuts import redirect
# from django.urls import reverse
# from .forms import ContactSubmissionForm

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
            # 'form': ContactSubmissionForm(),
            'is_local': settings.LOCAL,
        })
        return context


    # Optional: used only for traditional server deployments.
    # Not currently in use or tested.
    # See Email API updates
    # https://adamj.eu/tech/2025/12/03/django-whats-new-6.0/
    # def post(self, request, *args, **kwargs):
    #     context = self.get_context_data(**kwargs)
    #     form = ContactSubmissionForm(request.POST)

    #     if form.is_valid():
    #         submission = form.save()

    #         # Log form submission
    #         logger.info(
    #             f'Contact form submitted by {submission.name} ({submission.email})')

    #         # Prepare the email
    #         subject = f'Contact from {submission.name}'
    #         message = f'You received a new contact message from {submission.name} <{submission.email}>:\n\n{submission.message}'
    #         from_email = context['basics'].email
    #         recipient_list = [context['basics'].email]

    #         try:
    #             email = EmailMessage(
    #                 subject=subject,
    #                 body=message,
    #                 from_email=from_email,
    #                 to=recipient_list,
    #                 # allows developer to reply directly
    #                 reply_to=[submission.email],
    #             )
    #             email.send(fail_silently=False)
    #             logger.info(f'Email sent successfully to {recipient_list}')

    #             messages.success(
    #                 request, 'Thank you! Your message has been sent.')

    #         except Exception as e:
    #             logger.error(f'Error sending email: {e}')
    #             messages.error(
    #                 request, 'There was an error sending your message. Please try again later.')

    #         # Redirect to GET to prevent form resubmission. This resets form.
    #         return redirect(reverse('portfolio-home'))
    #     else:
    #         # Keep invalid form with errors
    #         context = self.get_context_data(**kwargs)
    #         context['form'] = form
    #         return self.render_to_response(context)
