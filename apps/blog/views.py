from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render

from .models import Blog, Category, Comment, Tag


def blog_grid(request):
    blogs = Blog.objects.filter(is_published=True)

    # SEARCH
    query = request.GET.get("q")
    if query:
        blogs = blogs.filter(title__icontains=query)

    # CATEGORY FILTER
    category_slug = request.GET.get("category")
    if category_slug:
        blogs = blogs.filter(category__slug=category_slug)

    # TAG FILTER
    tag_slug = request.GET.get("tag")
    if tag_slug:
        blogs = blogs.filter(tags__slug=tag_slug)

    paginator = Paginator(blogs, 12)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "categories": Category.objects.all(),
        "tags": Tag.objects.all(),
        "recent_posts": Blog.objects.filter(is_published=True)[:3],
    }
    return render(request, "frontend/blog/blog-grid.html", context)


from django.contrib import messages


def blog_details(request, slug):
    blog = get_object_or_404(Blog, slug=slug, is_published=True)

    if request.method == "POST":
        message = (request.POST.get("message") or "").strip()
        if message:
            Comment.objects.create(
                blog=blog,
                user=None,
                name=(request.POST.get("name") or "Guest").strip()[:100],
                message=message,
            )

        return redirect("blog:blog-details", slug=slug)

    context = {
        "blog": blog,
        "comments": blog.comments.filter(is_approved=True, parent__isnull=True),
        "categories": Category.objects.all(),
        "tags": Tag.objects.all(),
        "recent_posts": Blog.objects.filter(is_published=True).exclude(id=blog.id)[:3],
    }
    return render(request, "frontend/blog/blog-details.html", context)


from django.shortcuts import get_object_or_404, render

from .models import Blog, Category


def blog_by_category(request, slug):
    category = get_object_or_404(Category, slug=slug)
    blogs = Blog.objects.filter(category=category, is_published=True)

    context = {
        "category": category,
        "blogs": blogs,
    }
    return render(request, "frontend/blog/blog-grid.html", context)


def blog_by_tag(request, slug):
    tag = get_object_or_404(Tag, slug=slug)
    blogs = Blog.objects.filter(tags=tag, is_published=True)

    paginator = Paginator(blogs, 12)
    page_obj = paginator.get_page(request.GET.get("page"))

    context = {
        "page_obj": page_obj,
        "tag": tag,
        "categories": Category.objects.all(),
        "tags": Tag.objects.all(),
        "recent_posts": Blog.objects.filter(is_published=True)[:3],
    }
    return render(request, "frontend/blog/blog-grid.html", context)
