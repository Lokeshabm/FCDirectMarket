from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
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


class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('phone', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    search_fields = ('phone',)
    ordering = ('phone',)
    fieldsets = (
        (None, {'fields': ('phone', 'password')}),
        ('Personal info', {'fields': ('role',)}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login',)}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('phone', 'role', 'password1', 'password2', 'is_active', 'is_staff')
        }),
    )


admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(FarmerProfile)
admin.site.register(ConsumerProfile)
admin.site.register(FitisideProfile)
admin.site.register(ToolcomProfile)
admin.site.register(TransportProfile)
admin.site.register(StorageProfile)
admin.site.register(Notification)
