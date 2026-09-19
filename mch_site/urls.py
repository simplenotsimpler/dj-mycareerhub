from decouple import config
from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.urls import include, path
from django.views.generic.base import RedirectView

urlpatterns = [
    path('', include('portfolio.urls')),
    path('resumes/', include('resumes.urls'))
]

if settings.LOCAL:
    urlpatterns += [
        path('admin/', admin.site.urls),
        # redirect to generic favicon for admin
        # https://stackoverflow.com/questions/9371378/warning-not-found-favicon-ico-in-django
        path('favicon.ico', RedirectView.as_view(url='static/favicon.ico'))
    ]
else:
    # hide admin url per https://www.digitalocean.com/community/tutorials/how-to-harden-your-production-django-project
    # NOTE: if see repeated attempts to /admin, install django-admin-honeypot for better tracking
    urlpatterns += path(config('ADMIN_URL'), admin.site.urls),

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)
    # so static files work when test gunicorn locally
    # https://stackoverflow.com/questions/12800862/how-to-make-django-serve-static-files-with-gunicorn
    urlpatterns += staticfiles_urlpatterns()

admin.site.site_header = 'MyCareerHub Admin Portal'
admin.site.site_title = 'MyCareerHub Admin Portal'
admin.site.index_title = 'Site Administration'
