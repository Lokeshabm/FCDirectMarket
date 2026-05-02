from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from accounts.models import Notification
from .models import TransportOffer


@login_required
def dashboard(request):
    items = TransportOffer.objects.filter(provider=request.user).order_by('-created_at')
    return render(request, 'transportapp/dashboard.html', {'items': items})


@login_required
def upload(request):
    if request.method == 'POST':
        vehicle_type = request.POST.get('vehicle_type')
        route_from = request.POST.get('route_from')
        route_to = request.POST.get('route_to')
        price_per_km = request.POST.get('price_per_km')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        if vehicle_type and route_from and route_to and price_per_km:
            TransportOffer.objects.create(
                provider=request.user,
                vehicle_type=vehicle_type,
                route_from=route_from,
                route_to=route_to,
                price_per_km=price_per_km,
                description=description,
                image=image,
            )
            Notification.objects.create(
                title='New transport availability',
                message=f'{request.user.phone} uploaded transport from {route_from} to {route_to}.',
                recipient_role='farmer',
            )
            messages.success(request, 'Transport details uploaded successfully.')
            return redirect('transportapp:dashboard')
    return render(request, 'transportapp/upload.html')
