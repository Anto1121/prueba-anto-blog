from django.contrib import admin
from django.urls import path, include

from blog.views import (
    MiLoginView,
    cerrar_sesion
)


urlpatterns = [

    path(
        'admin/',
        admin.site.urls
    ),


    path(
        '',
        include('blog.urls')
    ),


    path(
        'accounts/login/',
        MiLoginView.as_view(),
        name='login'
    ),


    path(
        'accounts/logout/',
        cerrar_sesion,
        name='logout'
    ),

]