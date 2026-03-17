from django.contrib import admin
from .models import Post, Category
# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "published", "status")
    list_filter = ("status", "published", "author")
    search_fields = ("title", "content")
    prepopulated_fields = {"slug": ("title",)}
    raw_id_fields = ("author",)
    date_hierarchy = "published"
    ordering = ("status", "published")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)