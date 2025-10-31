from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BranchViewSet, CheckpointViewSet, AgencyViewSet

router = DefaultRouter()
router.register('branches', BranchViewSet, basename='branches')
router.register('checkpoints', CheckpointViewSet, basename='checkpoints')
router.register('agencies', AgencyViewSet, basename='agencies')

urlpatterns = [path('', include(router.urls))]
