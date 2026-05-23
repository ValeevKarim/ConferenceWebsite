import requests
from rest_framework import serializers
from rest_framework.exceptions import NotFound

from .models import Watchlist

CONFERENCE_SERVICE_URL = "http://conference-service:8000/api/conferences"

class WatchlistSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source="user.id", read_only=True)

    class Meta:
        model = Watchlist
        fields = ("id", "user_id", "conference_id", "status", "created_at")
        read_only_fields = ("id", "user_id", "created_at")

    def validate_conference_id(self, value):
        url = f"{CONFERENCE_SERVICE_URL}/{value}/"
        try:
            response = requests.get(url, timeout=5)
        except requests.RequestException as exc:
            raise serializers.ValidationError(
                "Conference service is unavailable."
            ) from exc

        if response.status_code == 404:
            raise NotFound("Conference not found.")
        if not response.ok:
            raise serializers.ValidationError("Could not verify conference.")

        return value

    def validate(self, attrs):
        user = self.context["request"].user
        conference_id = attrs.get("conference_id")
        if Watchlist.objects.filter(user=user, conference_id=conference_id).exists():
            raise serializers.ValidationError("Already exists")
        return attrs
