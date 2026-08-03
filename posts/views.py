from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import Http404
from django.db.models import Q
from .models import Post, Comment, Like, Reel, ChatMessage
from .forms import PostForm

def home_feed_view(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts/feed.html', {'posts': posts})

def profile_view(request, username):
    try:
        profile_user = User.objects.get(username=username)
    except User.DoesNotExist:
        raise Http404("User does not exist")
    
    user_posts = Post.objects.filter(user=profile_user)
    user_reels = Reel.objects.filter(user=profile_user)
    
    return render(request, 'posts/profile.html', {
        'profile_user': profile_user,
        'user_posts': user_posts,
        'user_reels': user_reels
    })

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('profile_view', username=request.user.username)
    else:
        form = PostForm()
    return render(request, 'posts/create_post.html', {'form': form})

@login_required
def like_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like_qs = Like.objects.filter(post=post, user=request.user)
    if like_qs.exists():
        like_qs.delete()
    else:
        Like.objects.create(post=post, user=request.user)
    return redirect('home_feed')

@login_required
def add_comment(request, post_id):
    if request.method == 'POST':
        post = get_object_or_404(Post, id=post_id)
        text = request.POST.get('text')
        if text:
            Comment.objects.create(post=post, user=request.user, text=text)
    return redirect('home_feed')

@login_required
def toggle_follow(request, username):
    target_user = get_object_or_404(User, username=username)
    if target_user != request.user:
        # Aapka follow/unfollow logic yahan hai
        pass
    return redirect('profile_view', username=username)

def reels_feed_view(request):
    reels = Reel.objects.all().order_by('-created_at')
    return render(request, 'posts/reels.html', {'reels': reels})

@login_required
def create_reel_view(request):
    if request.method == 'POST':
        video = request.FILES.get('video')
        caption = request.POST.get('caption', '')
        if video:
            Reel.objects.create(user=request.user, video=video, caption=caption)
            return redirect('reels')
    return render(request, 'posts/create_reel.html')

@login_required
def inbox_view(request):
    users = User.objects.exclude(id=request.user.id)
    return render(request, 'posts/inbox.html', {'users': users})

@login_required
def chat_room_view(request, username):
    other_user = get_object_or_404(User, username=username)
    if request.method == 'POST':
        msg = request.POST.get('message')
        if msg:
            ChatMessage.objects.create(sender=request.user, receiver=other_user, message=msg)
            return redirect('chat_room', username=username)
    
    messages = ChatMessage.objects.filter(
        (Q(sender=request.user) & Q(receiver=other_user)) | 
        (Q(sender=other_user) & Q(receiver=request.user))
    ).order_by('timestamp')
    
    return render(request, 'posts/chat_room.html', {'other_user': other_user, 'chat_messages': messages})

def story_view(request):
    return render(request, 'posts/story.html')
@login_required
def story_view(request):
    # Yahan active stories fetch kar sakte hain
    return render(request, 'posts/story.html')
from .models import Story

@login_required
def story_view(request):
    stories = Story.objects.all().order_by('-created_at')
    return render(request, 'posts/story.html', {'stories': stories})
@login_required
def search_view(request):
    query = request.GET.get('q', '')
    users = User.objects.filter(username__icontains=query) if query else []
    return render(request, 'posts/search.html', {'users': users, 'query': query})


@login_required
def edit_profile(request):
    if request.method == 'POST':
        request.user.first_name = request.POST.get('name', request.user.first_name)
        request.user.email = request.POST.get('email', request.user.email)
        request.user.save()
        
        bio = request.POST.get('bio')
        if bio is not None and hasattr(request.user, 'userprofile'):
            request.user.userprofile.bio = bio
            request.user.userprofile.save()
            
        return redirect('profile_view', username=request.user.username)
        
    return render(request, 'posts/edit_profile.html')
