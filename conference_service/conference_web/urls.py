from django.urls import path, include
from conference_web.views import ConferenceListView
from django.http import JsonResponse

def debug_headers(request):
    return JsonResponse({
        "REMOTE_ADDR": request.META.get("REMOTE_ADDR"),
        "HTTP_HOST": request.META.get("HTTP_HOST"),
        "CONTENT_TYPE": request.META.get("CONTENT_TYPE"),
        "HTTP_ACCEPT": request.META.get("HTTP_ACCEPT"),
        "X_FORWARDED_FOR": request.META.get("HTTP_X_FORWARDED_FOR"),
    })
app_name = 'conference_web'
urlpatterns = [
    path('conferences/', ConferenceListView.as_view(), name='conference_list'),
    path("conferences/debug/", debug_headers),
]