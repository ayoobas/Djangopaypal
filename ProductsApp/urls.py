from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_view



urlpatterns = [
    path('', views.ProductView, name='products'),
]+ static( settings.MEDIA_URL, document_root = settings.MEDIA_ROOT)