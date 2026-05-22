from django.urls import path, include
from conference_web.views import ConferenceListView

app_name = 'conference_web'
urlpatterns = [
    path('conferences', ConferenceListView.as_view(), name='conference_list')
]