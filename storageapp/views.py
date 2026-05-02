from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from accounts.models import Notification
from .models import StorageAvailability


@login_required
def dashboard(request):
    items = StorageAvailability.objects.filter(provider=request.user).order_by('-created_at')
    return render(request, 'storageapp/dashboard.html', {'items': items})


@login_required
def upload(request):
    if request.method == 'POST':
        storage_type = request.POST.get('storage_type')
        location = request.POST.get('location')
        capacity = request.POST.get('capacity')
        price_per_month = request.POST.get('price_per_month')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        if storage_type and location and capacity and price_per_month:
            StorageAvailability.objects.create(
                provider=request.user,
                storage_type=storage_type,
                location=location,
                capacity=capacity,
                price_per_month=price_per_month,
                description=description,
                image=image,
            )
            Notification.objects.create(
                title='New storage listing',
                message=f'{request.user.phone} added {storage_type} storage at {location}.',
                recipient_role='farmer',
            )
            messages.success(request, 'Storage availability uploaded successfully.')
            return redirect('storageapp:dashboard')
    return render(request, 'storageapp/upload.html')
