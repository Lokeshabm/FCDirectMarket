from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from accounts.models import Notification
from .models import ToolProduct


@login_required
def dashboard(request):
    items = ToolProduct.objects.filter(provider=request.user).order_by('-created_at')
    return render(request, 'toolcomapp/dashboard.html', {'items': items})


@login_required
def upload(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        category = request.POST.get('category')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image = request.FILES.get('image')
        if name and category and price:
            ToolProduct.objects.create(
                provider=request.user,
                name=name,
                category=category,
                description=description,
                price=price,
                image=image,
            )
            Notification.objects.create(
                title='New tool listing',
                message=f'{request.user.phone} uploaded a tool for {category}.',
                recipient_role='farmer',
            )
            messages.success(request, 'Tool uploaded successfully.')
            return redirect('toolcomapp:dashboard')
    return render(request, 'toolcomapp/upload.html')
