from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Branch, Checkpoint, Agency

@admin.register(Branch)
class BranchAdmin(ModelAdmin):
    list_display = ('title', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title',)
    actions = ['deactivate', 'activate']

    @admin.action(description='Деактивировать выбранные')
    def deactivate(self, request, qs):
        qs.update(is_active=False)

    @admin.action(description='Активировать выбранные')
    def activate(self, request, qs):
        qs.update(is_active=True)

@admin.register(Checkpoint)
class CheckpointAdmin(ModelAdmin):
    list_display = ('title', 'branch', 'type', 'is_active')
    list_filter = ('branch', 'type', 'is_active')
    search_fields = ('title', 'branch__title')
    autocomplete_fields = ('branch',)

@admin.register(Agency)
class AgencyAdmin(ModelAdmin):
    list_display = ('title', 'inn', 'phone', 'email', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'inn', 'email')