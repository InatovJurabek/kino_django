from django.urls import path

from apps.movies.api_endpoints import genre
from apps.movies.api_endpoints.movie import MovieDetail
from apps.movies.api_endpoints.movie import MovieList
from apps.movies.api_endpoints.movie import MovieAudioDetailView, MovieSubtitleDetailView

urlpatterns = [
    path('<int:pk>/', MovieDetail.MovieDetailView.as_view(), name='movie_detail'),
    path('genres/', genre.GenreListView.as_view(), name = 'genres_list'),
    path('movies/', MovieList.MovieListView.as_view(), name='movies_list'),
    path('movieaudios/<int:pk>/', MovieAudioDetailView.as_view(), name='movie-audio-detail'),
    path('moviesubtitles/<int:pk>/', MovieSubtitleDetailView.as_view(), name='movie-subtitle-detail'),
]
