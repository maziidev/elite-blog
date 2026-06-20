from django.shortcuts import get_object_or_404, render

from .models import Category, Page, Post


def get_recent_posts(exclude_slug=None):
    posts = Post.objects.filter(is_published=True)
    if exclude_slug:
        posts = posts.exclude(slug=exclude_slug)
    return posts[:5]

def home(request):
    posts = Post.objects.filter(is_published=True).select_related('author', 'category').prefetch_related('tags')
    categories = Category.objects.all()
    return render(request, 'blog/home.html', {
        'posts': posts,
        'recent_posts': get_recent_posts(),
        'categories': categories,
    })


def category_detail(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(is_published=True, category=category).select_related('author').prefetch_related('tags')
    categories = Category.objects.all()
    return render(request, 'blog/category_detail.html', {
        'category': category,
        'posts': posts,
        'recent_posts': get_recent_posts(),
        'categories': categories,
    })

def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug, is_published=True)
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'recent_posts': get_recent_posts(exclude_slug=slug),
        'categories': Category.objects.all(),
    })

def page_detail(request, slug):
    page = get_object_or_404(Page, slug=slug, is_published=True)
    return render(request, 'blog/page_detail.html', {
        'page': page,
        'recent_posts': get_recent_posts(),
        'categories': Category.objects.all(),
    })

TOPICS = [
    'Software Architecture',
    'Backend Development',
    'Frontend Development',
    'Developer Tools',
    'Engineering Culture',
    'System Design',
]

def about(request):
    return render(request, 'blog/about.html', {
        'recent_posts': get_recent_posts(),
        'topics': TOPICS,
        'categories': Category.objects.all(),
    })
