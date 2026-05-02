from django.db import models
from accounts.models import CustomUser

TOOL_CATEGORIES = [
    ('buy', 'Buy'),
    ('rent', 'Rent'),
]


class ToolProduct(models.Model):
    provider = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=140)
    category = models.CharField(max_length=20, choices=TOOL_CATEGORIES)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to='tool_images/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} ({self.category})'
