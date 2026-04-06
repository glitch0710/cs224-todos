from django.urls import path
from core import views

app_name = 'core'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('save_new_todo/', views.save_todo, name='save_todo'),
    path('edit/<str:pk>', views.edit_todo, name='edit_todo'),
]