from rest_framework import generics
from apps.movies.models import MovieAudio
from .serializers import MovieAudioDetailSerializer


class MovieAudioDetailView(generics.RetrieveAPIView):
    queryset = MovieAudio.objects.all()
    serializer_class = MovieAudioDetailSerializer

