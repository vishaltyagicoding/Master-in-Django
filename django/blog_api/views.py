from rest_framework import generics
from .serializers import PostSerializers
from blog.models import Post
from rest_framework.permissions import IsAuthenticated, BasePermission, SAFE_METHODS


class PostPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True
        return request.user == obj.author


class PostList(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Post.postobjects.all()
    serializer_class = PostSerializers

class PostDetail(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [PostPermission]
    queryset = Post.objects.all()
    serializer_class = PostSerializers
