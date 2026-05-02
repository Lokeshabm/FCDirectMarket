from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from accounts.models import Notification
from farmerapp.models import FarmerProduct
from fitsideapp.models import FitisideProduct
from toolcomapp.models import ToolProduct
from transportapp.models import TransportOffer
from storageapp.models import StorageAvailability


@login_required
def dashboard(request):
    return render(request, 'consumerapp/dashboard.html', {
        'notifications': Notification.objects.filter(recipient_role__in=[request.user.role, 'all']).order_by('-created_at'),
    })


@login_required
def market(request, category):
    items = FarmerProduct.objects.filter(category=category).order_by('-created_at')
    return render(request, 'consumerapp/market.html', {'items': items, 'category': category})


@login_required
def storage(request, storage_type):
    items = StorageAvailability.objects.filter(storage_type=storage_type).order_by('-created_at')
    return render(request, 'consumerapp/storage.html', {'items': items, 'storage_type': storage_type})


@login_required
def transporters(request):
    items = TransportOffer.objects.all().order_by('-created_at')
    return render(request, 'consumerapp/transporters.html', {'items': items})


@login_required
def notifications(request):
    items = Notification.objects.filter(recipient_role__in=[request.user.role, 'all']).order_by('-created_at')
    return render(request, 'consumerapp/notifications.html', {'notifications': items})


@login_required
def profile(request):
    return render(request, 'consumerapp/profile.html')
