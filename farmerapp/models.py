from django.db import models
from accounts.models import CustomUser

CROP_TYPES = [
    ('inorganic', 'Inorganic'),
    ('organic', 'Organic'),
]

TOOL_CATEGORIES = [
    ('buy', 'Buy'),
    ('rent', 'Rent'),
]

STORAGE_TYPES = [
    ('ac', 'AC'),
    ('normal', 'Normal'),
]


class FarmerProduct(models.Model):
    farmer = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=140)
    category = models.CharField(max_length=20, choices=CROP_TYPES)
    description = models.TextField(blank=True)
    quantity = models.CharField(max_length=80)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class ToolRentOffer(models.Model):
    farmer = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=140)
    category = models.CharField(max_length=20, choices=TOOL_CATEGORIES)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='tool_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} ({self.category})'


class TransportOffer(models.Model):
    farmer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='farmer_transport_offers')
    vehicle_type = models.CharField(max_length=140)
    route_from = models.CharField(max_length=140)
    route_to = models.CharField(max_length=140)
    price_per_km = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='transport_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.vehicle_type}: {self.route_from} to {self.route_to}'


class StorageAvailability(models.Model):
    farmer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='farmer_storage_availabilities')
    storage_type = models.CharField(max_length=20, choices=STORAGE_TYPES)
    location = models.CharField(max_length=140)
    capacity = models.CharField(max_length=120)
    price_per_month = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='storage_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.storage_type} storage at {self.location}'
