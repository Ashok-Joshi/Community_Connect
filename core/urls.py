from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('projects/', views.project_list, name='project_list'),
    path('projects/<int:project_id>/',
         views.project_detail, name='project_detail'),
    path('signup/', views.volunteer_signup, name='signup'),
    path('login/', views.volunteer_login, name='login'),
    path('logout/', views.volunteer_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('reset-password/', views.reset_password, name='reset_password'),
    path('projects/<int:project_id>/apply/',
         views.apply_to_project, name='apply_to_project'),
]
