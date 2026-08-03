from django.urls import path
from .views import (
    profile_view,
    create_post,
    home_feed_view,
    like_post,
    add_comment,
    toggle_follow,
    reels_feed_view,
    create_reel_view,
    inbox_view,
    chat_room_view,
    story_view
)

urlpatterns = [
    path('', home_feed_view, name='home_feed'),
    path('profile/<str:username>/', profile_view, name='profile_view'),
    path('create/', create_post, name='create_post'),
    path('like/<int:post_id>/', like_post, name='like_post'),
    path('comment/<int:post_id>/', add_comment, name='add_comment'),
    path('follow/<str:username>/', toggle_follow, name='toggle_follow'),
    path('reels/', reels_feed_view, name='reels'),
    path('reels/create/', create_reel_view, name='create_reel'),
    path('inbox/', inbox_view, name='inbox'),
    path('chat/<str:username>/', chat_room_view, name='chat_room'),
    path('story/', story_view, name='story'),
]
