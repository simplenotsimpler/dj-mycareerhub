from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path
from django.views.generic.base import RedirectView

urlpatterns = [
    path('', include('portfolio.urls')),
    path('resumes/', include('resumes.urls')),
    path('admin/', admin.site.urls),
    # redirect to generic favicon for admin
    # https://stackoverflow.com/questions/9371378/warning-not-found-favicon-ico-in-django
    path('favicon.ico', RedirectView.as_view(url='static/favicon.ico'))
]

# Serve uploaded media files (e.g., portfolio images) during local development.
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)


admin.site.site_header = 'MyCareerHub Admin Portal'
admin.site.site_title = 'MyCareerHub Admin Portal'
admin.site.index_title = 'Site Administration'
