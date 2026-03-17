from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Post(models.Model):
    class PostObjects(models.Manager):
        def get_queryset(self):
            return super().get_queryset().filter(status="published")

    options = (
        ("draft", "Draft"),
        ("published", "Published")
    )

    title = models.CharField(max_length=200)
    content = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    excerpt = models.CharField(max_length=255, blank=True, null=True)
    slug = models.SlugField(max_length=255, unique_for_date="published")
    published = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=options, default="published")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="blog_posts")

    objects = models.Manager()
    postobjects = PostObjects()

    class Meta:
        ordering = ("-published",)  


    def __str__(self):
        return self.title
