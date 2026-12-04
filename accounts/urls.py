from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('lecturer/', views.lecturer_dashboard, name='lecturer_dashboard'),
    path('requests/create/', views.create_internship_request, name='create_internship_request'),
    path('requests/<int:request_id>/<str:new_status>/', views.update_request_status, name='update_request_status'),
]
