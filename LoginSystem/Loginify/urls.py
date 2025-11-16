from django.urls import path
from . import views

urlpatterns = [
    path("hello", views.hello_world),

    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),  
    path('success/', views.login_view, name='success'),

    path('users/', views.user_list, name='user_list'),
    path('users/detail/', views.user_detail, name='user_detail'),
    path('users/update/', views.user_update, name='user_update'),
    path('users/delete/', views.user_delete, name='user_delete'),
    path('', views.login_view, name='home'),
]
