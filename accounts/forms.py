from django import forms
from django.contrib.auth import authenticate
from .models import CustomUser


class LoginForm(forms.Form):
    phone = forms.CharField(max_length=15, label='Phone Number')
    password = forms.CharField(widget=forms.PasswordInput, label='Password')

    def clean(self):
        cleaned_data = super().clean()
        phone = cleaned_data.get('phone')
        password = cleaned_data.get('password')
        if phone and password:
            user = authenticate(username=phone, password=password)
            if not user:
                raise forms.ValidationError('Invalid phone number or password.')
            cleaned_data['user'] = user
        return cleaned_data


class FarmerRegistrationForm(forms.Form):
    name = forms.CharField(max_length=120)
    phone = forms.CharField(max_length=15)
    agriculture_number = forms.CharField(max_length=50)
    aadhar_number = forms.CharField(max_length=30)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if CustomUser.objects.filter(phone=phone).exists():
            raise forms.ValidationError('This phone number is already registered.')
        return phone

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError('Passwords must match.')
        return cleaned_data


class ConsumerRegistrationForm(forms.Form):
    name = forms.CharField(max_length=120)
    phone = forms.CharField(max_length=15)
    aadhar_number = forms.CharField(max_length=30)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if CustomUser.objects.filter(phone=phone).exists():
            raise forms.ValidationError('This phone number is already registered.')
        return phone

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError('Passwords must match.')
        return cleaned_data


class ServiceProviderRegistrationForm(forms.Form):
    company_name = forms.CharField(max_length=140, label='Business / Company Name')
    contact_person = forms.CharField(max_length=120)
    address = forms.CharField(widget=forms.Textarea)
    gst_number = forms.CharField(max_length=50, required=False)
    details = forms.CharField(widget=forms.Textarea, required=False)
    phone = forms.CharField(max_length=15)
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        if CustomUser.objects.filter(phone=phone).exists():
            raise forms.ValidationError('This phone number is already registered.')
        return phone

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')
        if password and confirm_password and password != confirm_password:
            raise forms.ValidationError('Passwords must match.')
        return cleaned_data
