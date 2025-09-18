from django.urls import path, include

from apps.movies.api_endpoints import genre
from apps.movies.api_endpoints.movie import MovieDetail, MovieList
from apps.movies.api_endpoints.movie import MovieAudioDetailView, MovieSubtitleDetailView

urlpatterns = [
    path('<int:pk>/', MovieDetail.MovieDetailView.as_view(), name='movie_detail'),
    path('genres/', genre.GenreListView.as_view(), name='genres_list'),
    path('movies/', MovieList.MovieListView.as_view(), name='movies_list'),
    path("audio/<int:pk>/", MovieAudioDetailView.as_view(), name="movie-audio-detail"),
    path("subtitle/<int:pk>/", MovieSubtitleDetailView.as_view(), name="movie-subtitle-detail"),
    path('file/', include('apps.movies.api_endpoints.moviefile.urls')),  # 👈 faqat shu yetarli
]
