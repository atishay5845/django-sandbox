"""
URL configuration for sandbox project.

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
# from django.contrib import admin
from django.urls import path, re_path, include
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('base/',views.base, name='base'),
    path('about/', views.about, name='about'),
    path('form/', views.form, name='contact'),
    # path('exam/', views.examDuration, name='examDuration'),
    # path('exam/<str:subjectName>/', views.exam, name='exam'),
    # path('student/<int:id>', views.student, name='student'),
    # path('result/', views.result, name='result'),
    # re_path(r'^hallticket/(?P<id>[0-9]{6})/$', views.hallticket, name='hallticket'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)





































































# path('admin/', admin.site.urls),
#     path('', view=views.home, name='home'), # name is optional parameter
#     path('about/', views.about, name='about'),
#     path('contact/', views.contact, name='contact'),
#     path('animaldict/', views.animaldict, name='animaldict'),
#     path('check_item/<str:item>/', views.check_item, name='check_item'),
#     path('check_grade/<int:marks>/', views.check_grade, name='check_grade'),
#     path('menu/<str:item>/', views.menu, name='menu'),
#     re_path(r'^menu/(?P<item>\w+)/$', views.menu, name='menu'),# repath is used for regex this url will match any string
#     #repath for email mathing
#     re_path(r'^email/(?P<email>[\w.%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,4})/$', views.email, name='email'),
#     #repath for phone number matching
#     re_path(r'^phone/(?P<phone>\d{10})/$', views.phone, name='phone'),

#     #query parameter 
#     path('query/prod?brand=hp', views.query, name='query'),
#     path('sand/', include('sand.urls')),
