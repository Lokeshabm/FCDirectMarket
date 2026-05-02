from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('farmer/', include('farmerapp.urls')),
    path('consumer/', include('consumerapp.urls')),
    path('fitside/', include('fitsideapp.urls')),
    path('toolcom/', include('toolcomapp.urls')),
    path('transport/', include('transportapp.urls')),
    path('storage/', include('storageapp.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
