from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Guard, Shift

@admin.register(Guard)
class GuardAdmin(ModelAdmin):
    list_display = ('full_name', 'agency', 'phone', 'is_active')
    list_filter = ('agency', 'is_active')
    search_fields = ('full_name', 'phone', 'agency__title')
    autocomplete_fields = ('agency',)

@admin.register(Shift)
class ShiftAdmin(ModelAdmin):
    list_display = ('guard', 'branch', 'checkpoint', 'start_at', 'end_at')
    list_filter = ('branch', 'checkpoint')
    search_fields = ('guard__full_name',)
    autocomplete_fields = ('guard', 'branch', 'checkpoint')
