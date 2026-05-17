from django.urls import path, include
from .views import ConferenceViewSet

from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register('conferences', ConferenceViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]
