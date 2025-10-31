from django.contrib import admin
from unfold.admin import ModelAdmin
from django.db.models.functions import Now
from .models import Purpose, Visit

@admin.register(Purpose)
class PurposeAdmin(ModelAdmin):
    list_display = ('title', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title',)

@admin.register(Visit)
class VisitAdmin(ModelAdmin):
    list_display = ('entry_time', 'exit_time', 'fio', 'iin', 'car_plate', 'ttn', 'branch', 'checkpoint', 'is_vehicle')
    list_filter = ('branch', 'checkpoint', 'is_vehicle', 'purpose')
    search_fields = ('fio', 'iin', 'car_plate', 'ttn')
    autocomplete_fields = ('branch', 'checkpoint', 'purpose', 'agency')
    actions = ['mark_exit']

    @admin.action(description='Отметить выезд')
    def mark_exit(self, request, qs):
        qs.filter(exit_time__isnull=True).update(exit_time=Now())
