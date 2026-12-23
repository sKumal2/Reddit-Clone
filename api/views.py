from django.shortcuts import get_object_or_404
from rest_framework import generics

from communities.models import Community, Post
from .serializers import CommunitySerializer, PostSerializer, SignUpSerializer

class CommunityListView(generics.ListAPIView):
    queryset = Community.objects.all()
    serializer_class = CommunitySerializer

class PostDetailView(generics.RetrieveAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

class CommunityPostListView(generics.ListCreateAPIView):
    serializer_class = PostSerializer

    def get_queryset(self):
        slug = self.kwargs['slug']
        return Post.objects.filter(community__slug=slug).order_by('-created_at')

    def perform_create(self, serializer):
        slug = self.kwargs['slug']
        author = self.request.user
        community = get_object_or_404(Community, slug=slug)
        serializer.save(community=community, author=author)

class SignUpView(generics.CreateAPIView):
    serializer_class = SignUpSerializer
    permission_classes = []  # Allow anyone to sign up

