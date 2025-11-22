from django.contrib import admin
from .models import CustomUser, ContactMessage
from django.contrib.auth.admin import UserAdmin

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['username', 'email', 'phone_number', 'is_email_verified', 'is_staff', 'is_active']
    list_filter = ['is_email_verified', 'is_staff', 'is_active']
    search_fields = ['username', 'email', 'phone_number']
    ordering = ['-date_joined']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('phone_number',)}),
        ('Email Verification', {'fields': ('is_email_verified', 'email_verification_token', 'email_verification_token_created')}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('phone_number',)}),
        ('Email Verification', {'fields': ('is_email_verified',)}),
    )

    readonly_fields = ['email_verification_token', 'email_verification_token_created']

class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    ordering = ['-created_at']

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(ContactMessage, ContactMessageAdmin)
