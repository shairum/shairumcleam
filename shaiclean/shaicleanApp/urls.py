from django.urls import path
from . import views

urlpatterns = [
    path('', views.rpi, name='rpi'),
    path('about/', views.about, name='about'),
    path('catalog/', views.catalog, name='catalog'),
    path('service/<slug:service_slug>/', views.service_detail, name='service_detail'),
    path('category/<slug:cat_slug>/', views.show_category, name='category'),
    path('tag/<slug:tag_slug>/', views.show_tag_servicelist, name='tag'),
    path('add-service/', views.add_service, name='add_service'),
    path('map/', views.map_view, name='map'),
    path('chat/', views.chat_view, name='chat'),
    path('chat/api/', views.chat_api, name='chat_api'),
]