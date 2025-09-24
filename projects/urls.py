from django.urls import path
from . import views

urlpatterns = [
    path('project_list/', views.project_list, name='project_list'),
    path('project_detail/<int:pk>/', views.project_detail, name='project_detail'),
    


    # ADMIN URLS
    path('add_project/', views.add_project, name='add_project'),
    path('edit/<int:pk>/', views.edit_project, name='edit_project'),
    path('delete/<int:pk>/', views.delete_project, name='delete_project'),
    
]
