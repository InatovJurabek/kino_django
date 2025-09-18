from rest_framework import generics
from apps.meta.models import WatchSession
from .serializers import WatchSessionSerializer

from rest_framework.generics import CreateAPIView
from rest_framework.permissions import IsAuthenticated
from .serializers import LikeCreateSerializer



class WatchSessionCreateView(generics.CreateAPIView):
    queryset = WatchSession.objects.all()
    serializer_class = WatchSessionSerializer


class LikeCreateView(CreateAPIView):
    serializer_class = LikeCreateSerializer
    permission_classes = [IsAuthenticated]
