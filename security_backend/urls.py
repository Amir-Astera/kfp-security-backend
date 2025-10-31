from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('health/', include('health_check.urls')),
    path('api/', include('apps.visits.api.urls')),
    path('api/', include('apps.org.api.urls')),
]