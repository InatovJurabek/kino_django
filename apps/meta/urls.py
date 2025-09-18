from django.urls import path
from apps.meta.api_endpoints.watchsession import WatchSessionCreateView
from apps.meta.api_endpoints.like.views import LikeCreateView
from apps.meta.api_endpoints.comment.views import CommentCreateView, CommentListView

urlpatterns = [
    path("watch-session-create/", WatchSessionCreateView.as_view(), name="watch_session_create"),
    path("like/create/", LikeCreateView.as_view(), name="like-create"),
    path("comment/create/", CommentCreateView.as_view(), name="comment-create"),
    path("comment/list/", CommentListView.as_view(), name="comment-list"),
]
