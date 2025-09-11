from rest_framework import generics
from apps.movies.models import  MovieSubtitle
from .serializers import  MovieSubtitleDetailSerializer

class MovieSubtitleDetailView(generics.RetrieveAPIView):
    queryset = MovieSubtitle.objects.all()
    serializer_class = MovieSubtitleDetailSerializer
