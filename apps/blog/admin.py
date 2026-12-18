from django.contrib import admin

from .models import Blog, Category, Comment, Tag


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "category", "is_published", "created_at")
    list_filter = ("is_published", "category")
    search_fields = ("title", "content")
    prepopulated_fields = {"slug": ("title",)}


admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Comment)
