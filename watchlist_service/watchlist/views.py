from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .kafka_producer import produce_message
from .models import Watchlist
from .serializers import WatchlistSerializer


class WatchlistListCreateView(generics.ListCreateAPIView):
    serializer_class = WatchlistSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Watchlist.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        instance = serializer.save(user=self.request.user)
        produce_message({
            "user_id": instance.user_id,
            "conference_id": instance.conference_id,
            "status": instance.status,
        })
