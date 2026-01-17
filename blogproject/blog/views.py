from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from .models import Post, Category, Like
from django.http import JsonResponse


def home(request):
    category = request.GET.get('category')
    query = request.GET.get('q')

    posts = Post.objects.all().order_by('-created_at')

    if category:
        posts = posts.filter(category__name=category)

    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(category__name__icontains=query)
        )

    categories = Category.objects.all()

    # Add like count & liked status
    liked_posts = []
    if request.user.is_authenticated:
        liked_posts = Like.objects.filter(user=request.user).values_list('post_id', flat=True)

    return render(request, 'blog/home.html', {
        'posts': posts,
        'categories': categories,
        'liked_posts': liked_posts
    })


def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    liked_posts = []
    if request.user.is_authenticated:
        liked_posts = Like.objects.filter(
            user=request.user
        ).values_list('post_id', flat=True)

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'liked_posts': liked_posts,
    })


@login_required
def toggle_like(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    like, created = Like.objects.get_or_create(
        user=request.user,
        post=post
    )

    if not created:
        like.delete()
        liked = False
    else:
        liked = True

    like_count = Like.objects.filter(post=post).count()

    return JsonResponse({
        'liked': liked,
        'like_count': like_count
    })

