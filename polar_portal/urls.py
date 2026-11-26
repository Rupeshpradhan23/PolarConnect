from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from .views import home, about

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('about/', about, name='about'),
    path('repository/', include('repository.urls', namespace='repository')),
    path('education/', include('education.urls', namespace='education')),
    path('media/', include('media_library.urls', namespace='media_library')),
    path('outreach/', include('outreach.urls', namespace='outreach')),
    path('accounts/', include('accounts.urls', namespace='accounts')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
