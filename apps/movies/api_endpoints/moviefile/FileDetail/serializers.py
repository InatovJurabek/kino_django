from rest_framework import serializers
from apps.movies.models import MovieFile, Movie

from apps.movies.api_endpoints.movie.MovieDetail.serializers import MovieDetailSerializer
from apps.movies.api_endpoints.movie.MovieDetail.serializers import MovieDetailSerializer

        
class MovieDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'year', 'genre']


class MovieFileDetailSerializer(serializers.ModelSerializer):
    movie = MovieDetailSerializer(read_only=True)  

    class Meta:
        model = MovieFile
        fields = ['id', 'language', 'quality', 'file', 'movie']