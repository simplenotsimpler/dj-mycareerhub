# NOTE: This is a python package so no need to add it to Django apps
import re
from urllib.parse import urlparse

from django.http import HttpResponse
from django.utils.http import content_disposition_header
from django.views.generic import DetailView
from docxtpl import DocxTemplate

from core.models import Keyword
from core.utils import StaffRequiredMixin
from resumes.models import Resume

"""
  NOTE: views originally developed in the dj-mch-test-resume repo
"""


def clean_uri(string_uri):
    url = urlparse(string_uri)
    host_name = url.hostname.replace('www.', '')
    path_name = url.path

    return host_name + path_name


def clean_filename_part(value):
    value = value.strip()
    value = re.sub(r'[\s_-]+', '-', value)
    value = re.sub(r'[^\w-]', '', value)
    return value.strip('-')


def get_resume_filename(resume):
    candidate_name = clean_filename_part(resume.basics.name)
    target_position = clean_filename_part(resume.target_position)
    return f'{candidate_name}-{target_position}-Resume'

class ResumeContextMixin:
    def get_resume_context(self, resume):
        resume.basics.website = clean_uri(resume.basics.website)
        socials = resume.social_profiles.all()
        social_urls = [clean_uri(s.url) for s in socials]
        return {
            'basics': resume.basics,
            'is_public': resume.is_public,
            'phone': resume.basics.phone_national,
            'email': resume.email,
            'target_position': resume.target_position,
            'show_target_position': resume.show_target_position,
            'professional_profile': resume.professional_profile,
            'social_urls': social_urls,
            'skills': Keyword.group_by_skill(resume.keywords.all(), sort=True),
            'job_highlights': resume.job_highlights.get_highlights_grouped_by_job(sort=True),
            'educations': resume.educations.all(),
            'resume_filename': get_resume_filename(resume),
        }

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        resume = self.get_object()
        context.update(self.get_resume_context(resume))
        return context


class ResumeDetailView(StaffRequiredMixin, ResumeContextMixin, DetailView):
    model = Resume
    template_name = 'resume/resume.html'


class ResumeDocxView(StaffRequiredMixin, ResumeContextMixin, DetailView):

    model = Resume

    def render_to_response(self, context, **response_kwargs):
        # ← Make sure this path is correct
        tpl = DocxTemplate('templates/resume/resume_template.docx')
        tpl.render(context)

        filename = f'{context["resume_filename"]}.docx'

        response = HttpResponse(
            content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        )
        response['Content-Disposition'] = content_disposition_header(
            True,
            filename,
        )

        tpl.save(response)
        return response
