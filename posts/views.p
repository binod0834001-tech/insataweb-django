from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Post

def feed_view(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts/feed.html', {'posts': posts})

def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=profile_user).order_by('-created_at')
    return render(request, 'posts/profile.html', {'profile_user': profile_user, 'posts': posts})

@login_required
def create_post_view(request):
    if request.method == 'POST':
        caption = request.POST.get('caption', '')
        image = request.FILES.get('image')
        video = request.FILES.get('video')
        location = request.POST.get('location', '')

        Post.objects.create(
            author=request.user,
            caption=caption,
            image=image,
            video=video,
            location=location
        )
        return redirect('feed')
    return render(request, 'posts/create_post.html')

@login_required
def like_post_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    return redirect('feed')

@login_required
def settings_view(request):
    return render(request, 'posts/settings.html')

@login_required
def account_center_view(request):
    return render(request, 'posts/account_center.html')

@login_required
def security_settings_view(request):
    return render(request, 'posts/security_settings.html')

@login_required
def change_password_view(request):
    return render(request, 'posts/change_password.html')

@login_required
def instagram_change_password_view(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Your password was successfully updated!')
            return redirect('security_settings')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'posts/instagram_change_password.html', {'form': form})
@login_required
def repost_view(request, pk):
    post = get_object_or_404(Post, pk=pk)
    # यहाँ रीपोस्ट की लॉजिक या फीड पर रीडायरेक्ट कर सकते हैं
    return redirect('feed')
@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        pass
    return redirect('feed')
from django.shortcuts import render

def search_view(request):
    return render(request, "search.html")
@login_required
def reels_view(request):
    return render(request, 'posts/reels.html')

@login_required
def instagram_map(request):
    return render(request, 'posts/map.html')

@login_required
def ai_video_edit_view(request):
    return render(request, 'posts/ai_editor.html')

@login_required
def algorithm_controls_view(request):
    return render(request, 'posts/algorithm_controls.html')

@login_required
def search_view(request):
    return render(request, 'posts/search.html')

@login_required
def privacy_settings_view(request):
    return render(request, 'posts/privacy_settings.html')
@login_required
def edit_profile_view(request):
    return render(request, 'posts/edit_profile.html')
def custom_login_view(request):
    # अभी के लिए यह सिर्फ एक सिंपल पेज रेंडर करेगा
    return render(request, 'posts/login.html')
@login_required
def toggle_follow(request, username):
    # अभी के लिए यह सिर्फ वापस फ़ीड पेज पर भेज देगा
    return redirect('feed')
@login_required
def inbox_view(request):
    return render(request, 'posts/inbox.html')

@login_required
def chat_room_view(request, room_id):
    return render(request, 'posts/chat_room.html')

@login_required
def start_chat_view(request, username):
    return redirect('inbox')

@login_required
def ai_video_edit_view(request):
    return render(request, 'posts/ai_editor.html')

@login_required
def algorithm_controls_view(request):
    return render(request, 'posts/algorithm_controls.html')
@login_required
def two_factor_view(request):
    return render(request, 'posts/two_factor.html')
