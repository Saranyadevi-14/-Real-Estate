from django.contrib import admin
from .models import Property, Enquiry


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'location', 'price', 'property_type', 'is_approved', 'created_at']
    list_filter = ['property_type', 'is_approved', 'created_at']
    search_fields = ['title', 'location', 'owner__username']
    list_select_related = ['owner']
    ordering = ['-created_at']
    list_per_page = 25


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ['property', 'user', 'created_at']
    list_filter = ['created_at']
    search_fields = ['property__title', 'user__username']
    list_select_related = ['property', 'user']
    ordering = ['-created_at']
