from django.urls import path

from . import views

app_name = "blog"

urlpatterns = [
    path("", views.blog_grid, name="blog-grid"),
    path("category/<slug:slug>/", views.blog_by_category, name="category"),
    path("tag/<slug:slug>/", views.blog_by_tag, name="tag"),
    path("<slug:slug>/", views.blog_details, name="blog-details"),
]
