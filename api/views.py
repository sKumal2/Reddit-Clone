from django.shortcuts import get_object_or_404
from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db import transaction
from rest_framework.permissions import IsAuthenticated

from communities.models import Community, Post, Comment, Vote, Membership
from .serializers import CommunitySerializer, PostSerializer, SignUpSerializer, CommentSerializer, VoteSerializer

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

class PostCommentListView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer

    def get_queryset(self):
        post_id = self.kwargs['pk']
        return Comment.objects.filter(post__id=post_id).order_by('created_at')

    def perform_create(self, serializer):
        post_id = self.kwargs['pk']
        author = self.request.user
        post = get_object_or_404(Post, id=post_id)
        serializer.save(post=post, author=author)

class VoteView(APIView):
    def post(self, request, pk):
        post = get_object_or_404(Post, id=pk)

        serializer = VoteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        value = serializer.validated_data['value']

        vote, created = Vote.objects.update_or_create(
            post=post,
            user=request.user,
            defaults={'value': value}
        )

        code = status.HTTP_201_CREATED if created else status.HTTP_200_OK

        return Response({'post': post.id, 'value': vote.value, 'created': created}, status=code)

class MembershipView(APIView):
    def post(self, request, slug):
        community = get_object_or_404(Community, slug=slug)
        membership, created = community.memberships.get_or_create(user=request.user)
        code = status.HTTP_201_CREATED if created else status.HTTP_200_OK

        return Response({'community': community.slug, 'member':True}, status=code)

    def delete(self, request, slug):
        community = get_object_or_404(Community, slug=slug)
        Membership.objects.filter(user=request.user, community=community).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class CommunityListView(generics.ListCreateAPIView):       # was ListAPIView → now GET + POST
    queryset = Community.objects.all()
    serializer_class = CommunitySerializer

    def perform_create(self, serializer):
        with transaction.atomic():                          # both rows are saved, or neither
            community = serializer.save(creator=self.request.user)   # save() returns the new object
            community.memberships.create(user=self.request.user)     # creator auto-joins

# class UserProfileView(generics.ListAPIView):
#     serializer_class = PostSerializer  # Placeholder, replace with actual serializer for user profile
#     date_joined = get_object_or_404(User, username=self.kwargs['username']).date_joined
#     posts = Post.objects.filter(author__username=self.kwargs['username']).order_by('-created_at')

#     def get_object(self):
#         return self.request.user, date_joined, posts

class HomeFeedView(generics.ListAPIView):
    serializer_class = PostSerializer
    permission_classes = [IsAuthenticated]  # Allow any authenticated user to access the feed

    def get_queryset(self):
        user = self.request.user
        return Post.objects.filter(community__memberships__user=user).order_by('-created_at')

class NewsFeedView(generics.ListAPIView):
    queryset = Post.objects.order_by('-created_at')
    serializer_class = PostSerializer
