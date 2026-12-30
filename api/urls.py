from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from . import views

# Every path here is served under /api/ (see myserver/urls.py).
# Class-based views need .as_view(). Prefix names with "api-" so they don't
# clash with the HTML pages' URL names (e.g. "communities").
urlpatterns = [
    path('communities/', views.CommunityListView.as_view(), name='api-community-list'),
    path('communities/<slug:slug>/posts/', views.CommunityPostListView.as_view(), name='api-community-posts'),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name='api-post-detail'),
    path('auth/token/', obtain_auth_token, name='api-token-auth'),  # For obtaining auth tokens
    path('auth/signup/', views.SignUpView.as_view(), name='api-signup'),  # For user registration
    path('posts/<int:pk>/comments/', views.PostCommentListView.as_view(), name='api-post-comments'),
    path('posts/<int:pk>/votes/', views.VoteView.as_view(), name='api-post-votes'),
    path('communities/<slug:slug>/membership/', views.MembershipView.as_view(), name='api-community-membership'),
    path('feed/new/', views.NewsFeedView.as_view(), name='api-feed-new'),  # User feed endpoint
    path('feed/home/', views.HomeFeedView.as_view(), name='api-feed-home'),  # Home feed endpoint
    path ('users/<str:username>/', views.UserProfileView.as_view(), name='api-user-profile'),  # User profile endpoint
]
