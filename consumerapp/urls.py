from django.urls import path
from . import views

app_name = 'consumerapp'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('market/<str:category>/', views.market, name='market'),
    path('storage/<str:storage_type>/', views.storage, name='storage'),
    path('transporters/', views.transporters, name='transporters'),
    path('notifications/', views.notifications, name='notifications'),
    path('profile/', views.profile, name='profile'),
]