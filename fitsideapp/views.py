from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from accounts.models import Notification
from .models import FitisideProduct


@login_required
def dashboard(request):
    items = FitisideProduct.objects.filter(provider=request.user).order_by('-created_at')
    return render(request, 'fitsideapp/dashboard.html', {'items': items})


@login_required
def upload(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image = request.FILES.get('image')
        if name and category and price:
            FitisideProduct.objects.create(
                provider=request.user,
                name=name,
                category=category,
                description=description,
                price=price,
                image=image,
            )
            Notification.objects.create(
                title='New Fitiside product',
                message=f'{request.user.phone} uploaded {category} product {name}.',
                recipient_role='farmer',
            )
            messages.success(request, 'Fitiside product uploaded successfully.')
            return redirect('fitsideapp:dashboard')
    return render(request, 'fitsideapp/upload.html')
