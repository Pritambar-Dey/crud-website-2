from django.urls import path
from.import views

urlpatterns = [
    path('', views.homepage, name='homepage'),
    path('project/', views.project_list, name='project_list'),
    path('project/create/', views.project_create, name='project_create'),
    path('project/<int:pk>/edit/', views.project_edit, name='project_edit'),
    path('project/<int:pk>/delete/', views.project_delete, name='project_delete'),
]
