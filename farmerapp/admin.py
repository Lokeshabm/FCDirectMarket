from django.contrib import admin
from .models import FarmerProduct, StorageAvailability, ToolRentOffer, TransportOffer

admin.site.register(FarmerProduct)
admin.site.register(ToolRentOffer)
admin.site.register(TransportOffer)
admin.site.register(StorageAvailability)
