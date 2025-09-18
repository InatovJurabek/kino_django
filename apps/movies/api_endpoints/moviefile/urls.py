from django.urls import path
from .FileDetail.views import MovieFileDetailView

urlpatterns = [
    path("<int:pk>/", MovieFileDetailView.as_view(), name="movie-file-detail"),
]
