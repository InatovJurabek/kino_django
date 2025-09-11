from rest_framework import serializers

from apps.movies.models import MovieAudio

class MovieAudioSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieAudio
        fields= ['id', 'name', 'language', 'movie']