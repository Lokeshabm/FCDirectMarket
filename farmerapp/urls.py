from django.urls import path
from . import views

app_name = 'farmerapp'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('market/<str:category>/', views.market, name='market'),
    path('fitside/<str:category>/', views.fitside_list, name='fitside'),
    path('transporters/', views.transporters, name='transporters'),
    path('tools/<str:category>/', views.tools, name='tools'),
    path('storage/<str:storage_type>/', views.storage, name='storage'),
    path('upload/product/', views.upload_product, name='upload_product'),
    path('upload/tool/', views.upload_tool, name='upload_tool'),
    path('upload/transport/', views.upload_transport, name='upload_transport'),
    path('upload/storage/', views.upload_storage, name='upload_storage'),
    path('profile/', views.profile, name='profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
]
