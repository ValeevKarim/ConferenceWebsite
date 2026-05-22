from django.urls import path

from .views import WatchlistListCreateView

urlpatterns = [
    path("", WatchlistListCreateView.as_view(), name="watchlist"),
]
