from django import forms
from .models import Post, Reel

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['image', 'caption']

class ReelForm(forms.ModelForm):
    class Meta:
        model = Reel
        fields = [
            'video',
            'cover',
            'caption',
            'location',
            'hashtags',
        ]
