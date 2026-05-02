from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import HttpResponseRedirect, get_object_or_404, redirect, render
from django.urls import reverse

from .forms import (
    ConsumerRegistrationForm,
    FarmerRegistrationForm,
    LoginForm,
    ServiceProviderRegistrationForm,
)
from .models import (
    CustomUser,
    ConsumerProfile,
    FitisideProfile,
    FarmerProfile,
    Notification,
    StorageProfile,
    ToolcomProfile,
    TransportProfile,
)


ROLE_MAP = {
    'farmer': 'Farmer',
    'consumer': 'Consumer',
    'fitside': 'Fitiside Company',
    'toolcom': 'Tools Company',
    'transporter': 'Transporter',
    'storage': 'Storage Provider',
}


def home(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')
    return redirect('accounts:login')


def login_view(request):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')

    form = LoginForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.cleaned_data['user']
        login(request, user)
        return redirect('accounts:dashboard')

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('accounts:login')


def choose_role(request):
    return render(request, 'accounts/select_role.html', {'roles': ROLE_MAP})


def register(request, role):
    if request.user.is_authenticated:
        return redirect('accounts:dashboard')

    if role == 'farmer':
        form_class = FarmerRegistrationForm
    elif role == 'consumer':
        form_class = ConsumerRegistrationForm
    else:
        form_class = ServiceProviderRegistrationForm

    form = form_class(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        data = form.cleaned_data
        password = data['password']
        phone = data['phone']
        user = CustomUser.objects.create_user(phone=phone, password=password, role=role)

        if role == 'farmer':
            FarmerProfile.objects.create(
                user=user,
                name=data['name'],
                agriculture_number=data['agriculture_number'],
                aadhar_number=data['aadhar_number'],
            )
            Notification.objects.create(
                title='New farmer joined MarketPro',
                message=f'Farmer {data["name"]} joined the platform.',
                recipient_role='all',
            )
        elif role == 'consumer':
            ConsumerProfile.objects.create(
                user=user,
                name=data['name'],
                aadhar_number=data['aadhar_number'],
            )
            Notification.objects.create(
                title='Welcome new consumer',
                message=f'Consumer {data["name"]} joined MarketPro.',
                recipient_role='all',
            )
        elif role == 'fitside':
            FitisideProfile.objects.create(
                user=user,
                company_name=data['company_name'],
                contact_person=data['contact_person'],
                address=data['address'],
                gst_number=data['gst_number'],
                details=data['details'],
            )
        elif role == 'toolcom':
            ToolcomProfile.objects.create(
                user=user,
                company_name=data['company_name'],
                contact_person=data['contact_person'],
                address=data['address'],
                gst_number=data['gst_number'],
                details=data['details'],
            )
        elif role == 'transporter':
            TransportProfile.objects.create(
                user=user,
                company_name=data['company_name'],
                contact_person=data['contact_person'],
                address=data['address'],
                license_number=data.get('gst_number', ''),
                details=data['details'],
            )
        elif role == 'storage':
            StorageProfile.objects.create(
                user=user,
                provider_name=data['company_name'],
                contact_person=data['contact_person'],
                address=data['address'],
                gst_number=data['gst_number'],
                details=data['details'],
            )

        login(request, user)
        return redirect('accounts:dashboard')

    return render(request, 'accounts/register.html', {'form': form, 'role': role, 'role_name': ROLE_MAP.get(role, 'User')})


@login_required
def dashboard(request):
    role = request.user.role
    if role == 'farmer':
        return redirect('farmerapp:dashboard')
    if role == 'consumer':
        return redirect('consumerapp:dashboard')
    if role == 'fitside':
        return redirect('fitsideapp:dashboard')
    if role == 'toolcom':
        return redirect('toolcomapp:dashboard')
    if role == 'transporter':
        return redirect('transportapp:dashboard')
    if role == 'storage':
        return redirect('storageapp:dashboard')
    return redirect('accounts:login')


@login_required
def notifications(request):
    user_role = request.user.role
    notes = Notification.objects.filter(recipient_role__in=[user_role, 'all']).order_by('-created_at')
    return render(request, 'accounts/notifications.html', {'notifications': notes})
