from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from shaicleanApp import urls as app_urls

admin.site.site_header = "Панель администрирования SHAIRUM"
admin.site.index_title = "Управление услугами клининга"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include(app_urls)),
    path('users/', include('users.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)