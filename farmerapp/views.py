from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from accounts.models import Notification
from fitsideapp.models import FitisideProduct
from storageapp.models import StorageAvailability
from toolcomapp.models import ToolProduct
from transportapp.models import TransportOffer
from .models import FarmerProduct, StorageAvailability as FarmerStorage, ToolRentOffer, TransportOffer as FarmerTransport


def _notifications_for_user(user):
    return Notification.objects.filter(recipient_role__in=[user.role, 'all']).order_by('-created_at')


@login_required
def dashboard(request):
    products = FarmerProduct.objects.filter(farmer=request.user).order_by('-created_at')
    tool_offers = ToolRentOffer.objects.filter(farmer=request.user).order_by('-created_at')
    transport_offers = FarmerTransport.objects.filter(farmer=request.user).order_by('-created_at')
    storage_offers = FarmerStorage.objects.filter(farmer=request.user).order_by('-created_at')
    return render(request, 'farmerapp/dashboard.html', {
        'products': products,
        'tool_offers': tool_offers,
        'transport_offers': transport_offers,
        'storage_offers': storage_offers,
        'notifications': _notifications_for_user(request.user),
    })


@login_required
def market(request, category):
    items = FarmerProduct.objects.filter(category=category).order_by('-created_at')
    return render(request, 'farmerapp/market.html', {'items': items, 'category': category})


@login_required
def fitside_list(request, category):
    items = FitisideProduct.objects.filter(category=category).order_by('-created_at')
    return render(request, 'farmerapp/fitside.html', {'items': items, 'category': category})


@login_required
def transporters(request):
    items = TransportOffer.objects.all().order_by('-created_at')
    return render(request, 'farmerapp/transporters.html', {'items': items})


@login_required
def tools(request, category):
    items = ToolProduct.objects.filter(category=category).order_by('-created_at')
    return render(request, 'farmerapp/tools.html', {'items': items, 'category': category})


@login_required
def storage(request, storage_type):
    items = StorageAvailability.objects.filter(storage_type=storage_type).order_by('-created_at')
    return render(request, 'farmerapp/storage.html', {'items': items, 'storage_type': storage_type})


@login_required
def upload_product(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category')
        description = request.POST.get('description')
        quantity = request.POST.get('quantity')
        price = request.POST.get('price')
        image = request.FILES.get('image')
        if name and category and quantity and price:
            FarmerProduct.objects.create(
                farmer=request.user,
                name=name,
                category=category,
                description=description,
                quantity=quantity,
                price=price,
                image=image,
            )
            Notification.objects.create(
                title='New crop added',
                message=f'{request.user.phone} added a new {category} crop: {name}.',
                recipient_role='consumer',
            )
            messages.success(request, 'Product uploaded successfully.')
            return redirect('farmerapp:dashboard')
    return render(request, 'farmerapp/upload_product.html')


@login_required
def upload_tool(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image = request.FILES.get('image')
        if name and category and price:
            ToolRentOffer.objects.create(
                farmer=request.user,
                name=name,
                category=category,
                description=description,
                price=price,
                image=image,
            )
            Notification.objects.create(
                title='New tool listing',
                message=f'{request.user.phone} uploaded a tool under {category}.',
                recipient_role='farmer',
            )
            messages.success(request, 'Tool uploaded successfully.')
            return redirect('farmerapp:dashboard')
    return render(request, 'farmerapp/upload_tool.html')


@login_required
def upload_transport(request):
    if request.method == 'POST':
        vehicle_type = request.POST.get('vehicle_type')
        route_from = request.POST.get('route_from')
        route_to = request.POST.get('route_to')
        price_per_km = request.POST.get('price_per_km')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        if vehicle_type and route_from and route_to and price_per_km:
            FarmerTransport.objects.create(
                farmer=request.user,
                vehicle_type=vehicle_type,
                route_from=route_from,
                route_to=route_to,
                price_per_km=price_per_km,
                description=description,
                image=image,
            )
            Notification.objects.create(
                title='New transport offer',
                message=f'{request.user.phone} offered transport from {route_from} to {route_to}.',
                recipient_role='consumer',
            )
            messages.success(request, 'Transport details uploaded successfully.')
            return redirect('farmerapp:dashboard')
    return render(request, 'farmerapp/upload_transport.html')


@login_required
def upload_storage(request):
    if request.method == 'POST':
        storage_type = request.POST.get('storage_type')
        location = request.POST.get('location')
        capacity = request.POST.get('capacity')
        price_per_month = request.POST.get('price_per_month')
        description = request.POST.get('description')
        image = request.FILES.get('image')
        if storage_type and location and capacity and price_per_month:
            FarmerStorage.objects.create(
                farmer=request.user,
                storage_type=storage_type,
                location=location,
                capacity=capacity,
                price_per_month=price_per_month,
                description=description,
                image=image,
            )
            Notification.objects.create(
                title='New storage availability',
                message=f'{request.user.phone} added {storage_type} storage at {location}.',
                recipient_role='consumer',
            )
            messages.success(request, 'Storage availability uploaded successfully.')
            return redirect('farmerapp:dashboard')
    return render(request, 'farmerapp/upload_storage.html')


@login_required
def profile(request):
    return render(request, 'farmerapp/profile.html')


@login_required
def edit_profile(request):
    messages.info(request, 'Profile editing is available through admin or future enhancements.')
    return redirect('farmerapp:profile')
