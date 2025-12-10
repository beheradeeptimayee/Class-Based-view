"""
URL configuration for ClassbasedView project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from app.views import *
from django.views.generic import TemplateView
urlpatterns = [
    path('admin/', admin.site.urls),

    path('fbv_string/',fbv_string,name='fbv_string'),
    path('cbv_string/',cbv_string.as_view(),name='cbv_string'),


    path('Fbv_htmlpage',Fbv_htmlpage,name='Fbv_htmlpage'),
    path('Cbv_htmlpage/',Cbv_htmlpage.as_view(),name='Cbv_htmlpage'),

    path('insert_by_FBV/',insert_by_FBV,name='insert_by_FBV'),
    path('insert_by_CBV/',insert_by_CBV.as_view(),name='nsert_by_CBV'),
    
    path('Direct/',TemplateView.as_view(template_name='Direct.html')),
]
