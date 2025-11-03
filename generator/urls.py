from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MockupViewSet

router = DefaultRouter()
router.register(r'mockups', MockupViewSet, basename='mockup')

urlpatterns = [
    path('api/v1/', include(router.urls)),
]