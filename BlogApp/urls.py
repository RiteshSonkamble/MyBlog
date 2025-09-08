from django.urls import path
from BlogApp import views
from django.conf.urls.static import static
from django.conf import settings
from .views import create_post

urlpatterns = [
    path('Content',views.create_post,),
    path('dashboard',views.dashboard),
    path('medit/<mid>',views.medit),
    path('mdelete/<mid>',views.mdelete),
    path('register',views.register),
    path('login',views.user_login),
    path('user_logout',views.user_logout),
    path('price',views.price),
    path('pay',views.pay),
    path('paymentsuccess',views.paymentsuccess),
]