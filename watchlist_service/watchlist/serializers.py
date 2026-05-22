from rest_framework import serializers

from .models import Watchlist


class WatchlistSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField(source="user.id", read_only=True)

    class Meta:
        model = Watchlist
        fields = ("id", "user_id", "conference_id", "status", "created_at")
        read_only_fields = ("id", "user_id", "created_at")

    def validate(self, attrs):
        user = self.context['request'].user
        conference_id = attrs.get('conference_id')
        if Watchlist.objects.filter(user=user, conference_id=conference_id).exists():
            raise serializers.ValidationError(
                'Already exists'
            )
        return attrs
