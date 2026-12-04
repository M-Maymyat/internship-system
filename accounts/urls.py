<<<<<<< HEAD
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='home'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('lecturer/', views.lecturer_dashboard, name='lecturer_dashboard'),
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
    path("requests/new/", views.create_internship_request, name="request_create"),
    path("requests/<int:pk>/review/", views.review_internship_request, name="request_review"),
]
=======
from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('lecturer/', views.lecturer_dashboard, name='lecturer_dashboard'),
    path('profile/', views.profile, name='profile'),
    path('register/', views.register, name='register'),
]
>>>>>>> bc9402e45a7dcafe88edafd1810052362360dbbe
