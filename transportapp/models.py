from django.db import models
from accounts.models import CustomUser


class TransportOffer(models.Model):
    provider = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='provider_transport_offers')
    vehicle_type = models.CharField(max_length=140)
    route_from = models.CharField(max_length=140)
    route_to = models.CharField(max_length=140)
    price_per_km = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='transport_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.vehicle_type}: {self.route_from} to {self.route_to}'
