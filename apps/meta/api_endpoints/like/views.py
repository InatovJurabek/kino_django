from rest_framework import generics
from apps.meta.models import Like
from .serializers import LikeSerializer

class LikeCreateView(generics.CreateAPIView):
    queryset = Like.objects.all()
    serializer_class = LikeSerializer
