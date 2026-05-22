from django.shortcuts import render
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator
from conference_api.models import Conference
from django.views.generic import ListView, DetailView

# Create your views here.
@method_decorator(cache_page(60*60), name='dispatch')
class ConferenceListView(ListView):
    queryset = Conference.objects.all()
    template_name = 'conferences/conference_list.html'
    context_object_name = 'conferences'
