from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response

from apps.movies.api_endpoints.movie.MovieDetail.serializers import MovieDetailSerializer
from apps.movies.api_endpoints.moviefile.FileDetail.serializers import MovieFileDetailSerializer
from apps.movies.models import MovieFile


class MovieFileDetailView(APIView):
    def get(self,request, pk):
        movie_file = get_object_or_404(MovieFile, id=pk)
        movie = movie_file.movie
        serializer = MovieFileDetailSerializer(movie_file)
        serializer = MovieDetailSerializer(movie)
        return Response(serializer.data)
    
__all__ = ['MovieFileDetailView']