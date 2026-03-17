from rest_framework import serializers
from blog.models import Post

class PostSerializers(serializers.ModelSerializer):
    # title = serializers.CharField(max_length=200)
    # content = serializers.CharField()
    # excerpt = serializers.CharField()
    # slug = serializers.CharField()
    # published = serializers.DateTimeField()
    # status = serializers.CharField()

    class Meta:
        fields = "__all__"
        model = Post
