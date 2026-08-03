from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from posts import views


urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('search/', views.search_view, name='search_view'),
    path('edit-profile/', views.edit_profile, name='edit_profile'),
    path('post/<str:username>/', views.profile_view, name='profile_view'),
    path('', include('posts.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

