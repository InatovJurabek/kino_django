from rest_framework import serializers

from apps.movies.models import Movie

class MovieListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = ['id', 'title', 'genres', 'country', 'description', 'age_restriction', 'year', 'release_year']
        