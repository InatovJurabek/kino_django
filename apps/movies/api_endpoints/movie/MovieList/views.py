from rest_framework import generics
from apps.movies.models import Movie
from .serializers import MovieListSerializer

class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializer
