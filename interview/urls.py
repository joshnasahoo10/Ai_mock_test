from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('register/', views.register_user, name='register'),

    path('teacher-login/', views.teacher_login, name='teacher_login'),
    path('register1/', views.register_teacher, name='register_teacher'),

    path('start/', views.start_interview, name='start'),
    path('submit/', views.submit_interview, name='submit'),

    path('dashboard/', views.teacher_dashboard, name='dashboard'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('graph/', views.performance_graph, name='graph'),

]