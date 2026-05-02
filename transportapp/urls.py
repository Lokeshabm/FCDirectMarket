from django.urls import path
from . import views

app_name = 'transportapp'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('upload/', views.upload, name='upload'),
]