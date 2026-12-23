"""
URL configuration for main project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from news import views
from book_blog import views as book_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('news_response/', views.news_view),
    path('about_me/', views.about_me_view),
    path('favourite_books/', book_views.favourite_books),
    path('favourite_authors/', book_views.favourite_authors),
    path('about_ich/', book_views.about_ich)
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)