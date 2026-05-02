from django.db import models
from accounts.models import CustomUser

PRODUCT_TYPES = [
    ('inorganic', 'Inorganic'),
    ('organic', 'Organic'),
]


class FitisideProduct(models.Model):
    provider = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=140)
    category = models.CharField(max_length=20, choices=PRODUCT_TYPES)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='fitside_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} ({self.category})'
