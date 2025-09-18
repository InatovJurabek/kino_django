from django.urls import path
from .WatchSessionCreate.views import  WatchSessionCreateView


urlpatterns = [
    path("create/", WatchSessionCreateView.as_view(), name="watchsession-create"),
]
