from rest_framework import serializers

from apps.movies.models import MovieAudio

class MovieAudioListSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieAudio
        fields = ['id', 'name', 'language', 'movie']