from django.db import models
from accounts.models import CustomUser

STORAGE_TYPES = [
    ('ac', 'AC'),
    ('normal', 'Normal'),
]


class StorageAvailability(models.Model):
    provider = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='provider_storage_availabilities')
    storage_type = models.CharField(max_length=20, choices=STORAGE_TYPES)
    location = models.CharField(max_length=140)
    capacity = models.CharField(max_length=120)
    price_per_month = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='storage_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.storage_type} storage at {self.location}'
