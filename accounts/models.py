from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.db import models

ROLE_CHOICES = [
    ('farmer', 'Farmer'),
    ('consumer', 'Consumer'),
    ('fitside', 'Fitiside Company'),
    ('toolcom', 'Tools Company'),
    ('transporter', 'Transporter'),
    ('storage', 'Storage Provider'),
    ('all', 'All'),
]


class CustomUserManager(BaseUserManager):
    def create_user(self, phone, password=None, role='consumer', **extra_fields):
        if not phone:
            raise ValueError('A phone number is required.')
        user = self.model(phone=phone, role=role, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, phone, password, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(phone, password, role='farmer', **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    phone = models.CharField(max_length=15, unique=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES[:-1], default='consumer')
    is_staff = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = []

    def __str__(self):
        return f'{self.phone} ({self.get_role_display()})'


class FarmerProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=120)
    agriculture_number = models.CharField(max_length=50)
    aadhar_number = models.CharField(max_length=30)

    def __str__(self):
        return self.name


class ConsumerProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    name = models.CharField(max_length=120)
    aadhar_number = models.CharField(max_length=30)

    def __str__(self):
        return self.name


class FitisideProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=140)
    contact_person = models.CharField(max_length=120)
    address = models.TextField()
    gst_number = models.CharField(max_length=50, blank=True)
    details = models.TextField(blank=True)

    def __str__(self):
        return self.company_name


class ToolcomProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=140)
    contact_person = models.CharField(max_length=120)
    address = models.TextField()
    gst_number = models.CharField(max_length=50, blank=True)
    details = models.TextField(blank=True)

    def __str__(self):
        return self.company_name


class TransportProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=140)
    contact_person = models.CharField(max_length=120)
    address = models.TextField()
    license_number = models.CharField(max_length=80, blank=True)
    details = models.TextField(blank=True)

    def __str__(self):
        return self.company_name


class StorageProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    provider_name = models.CharField(max_length=140)
    contact_person = models.CharField(max_length=120)
    address = models.TextField()
    gst_number = models.CharField(max_length=50, blank=True)
    details = models.TextField(blank=True)

    def __str__(self):
        return self.provider_name


class Notification(models.Model):
    title = models.CharField(max_length=180)
    message = models.TextField()
    recipient_role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='all')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} - {self.recipient_role}'
