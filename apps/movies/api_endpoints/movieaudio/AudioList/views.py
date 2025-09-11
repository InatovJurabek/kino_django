from rest_framework import generics
from apps.movies.models import MovieAudio
from .serializers import MovieAudioListSerializer

class MovieAudioView(generics.ListAPIView):
    queryset = MovieAudio.objects.all()
    serializer_class = MovieAudioListSerializer