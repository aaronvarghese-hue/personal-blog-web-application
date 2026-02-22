from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse, HttpResponseForbidden
from django.db.models import Q
from django.contrib import messages
from .models import Post, Category, Like, Comment
from .forms import PostForm, CommentForm, SignupForm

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

    # ---------- LIKES ----------
    liked_posts = []
    if request.user.is_authenticated:
        liked_posts = Like.objects.filter(
            user=request.user
        ).values_list('post_id', flat=True)

    # ---------- COMMENTS ----------
    comments = post.comments.all().order_by('-created_at')

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')

        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
            return redirect('post_detail', post_id=post.id)
    else:
        comment_form = CommentForm()

    return render(request, 'blog/post_detail.html', {
        'post': post,
        'liked_posts': liked_posts,
        'comments': comments,
        'comment_form': comment_form,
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


def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please login.")
            return redirect('login')   # ✅ THIS IS THE FIX
    else:
        form = SignupForm()

    return render(request, 'blog/signup.html', {'form': form})


@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()

    return render(request, 'blog/create_post.html', {'form': form})


@login_required
def edit_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    if post.author != request.user:
        return HttpResponseForbidden("You are not allowed to edit this post.")

    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)

        if form.is_valid():
            post = form.save(commit=False)

            # REMOVE IMAGE IF CHECKED
            if request.POST.get('remove_image'):
                if post.image:
                    post.image.delete(save=False)
                post.image = None

            post.save()
            return redirect('post_detail', post_id=post.id)

    else:
        form = PostForm(instance=post)

    return render(request, 'blog/edit_post.html', {'form': form})


@login_required
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    # Permission check
    if post.author != request.user:
        return HttpResponseForbidden("You are not allowed to delete this post.")

    if request.method == 'POST':
        post.delete()
        return redirect('home')

    return render(request, 'blog/delete_post.html', {'post': post})


def user_profile(request, username):
    user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=user).order_by('-created_at')

    context = {
        'profile_user': user,
        'posts': posts,
    }

    return render(request, 'blog/user_profile.html', context)


@login_required
def edit_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if request.user != comment.user:
        return HttpResponseForbidden("You are not allowed to edit this comment.")

    if request.method == "POST":
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            return redirect('post_detail', post_id=comment.post.id)
    else:
        form = CommentForm(instance=comment)

    return render(request, 'blog/edit_comment.html', {'form': form})


@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)

    if request.user != comment.user:
        return HttpResponseForbidden("You are not allowed to delete this comment.")

    post_id = comment.post.id
    comment.delete()
    return redirect('post_detail', post_id=post_id)
