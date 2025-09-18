from rest_framework import serializers
from apps.meta.models import WatchSession
from rest_framework import serializers
from apps.meta.models import Like


class WatchSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WatchSession
        fields = "__all__"   


class LikeCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Like
        fields = ["movie", "watch_session"]

    def create(self, validated_data):
        user = self.context["request"].user
        return Like.objects.create(user=user, **validated_data)
