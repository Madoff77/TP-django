from django.urls import path
from . import views


urlpatterns = [
# Pages communes
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),


# Chemins génériques demandés dans l’énoncé
    path('liste/', views.task_list_view, name='list'),
    path('liste/filtre/', views.task_active_view, name='list_filtered'),
    path('detail/<int:id>/', views.task_detail_view, name='detail'),


# Alias spécifiques au sujet To‑Do
    path('tasks/', views.task_list_view, name='tasks'),
    path('tasks/active/', views.task_active_view, name='tasks_active'),
    path('tasks/<int:id>/', views.task_detail_view, name='task_detail'),
    path('tasks/<int:id>/toggle/', views.task_toggle_view, name='task_toggle'),

    path('tasks/add/', views.task_create_view, name='task_add'),
]