from rest_framework import serializers

from conference_api.models import Conference

class ConferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conference
        fields = ['name', 'id', 'date', 'place', 'deadline']
