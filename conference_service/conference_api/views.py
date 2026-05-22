from django.shortcuts import render
from rest_framework import viewsets
from .serializers import ConferenceSerializer
from .models import Conference



class ConferenceViewSet(viewsets.ModelViewSet):
    queryset = Conference.objects.all()
    serializer_class = ConferenceSerializer
# Create your views here.

