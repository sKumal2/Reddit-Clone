from rest_framework import serializers
from django.contrib.auth.models import User
from communities.models import Comment, Community, Post, Vote

class CommunitySerializer(serializers.ModelSerializer):
    creator = serializers.StringRelatedField(read_only=True)
   
    class Meta:
        model = Community
        read_only_fields = ('id', 'creator', 'created_at', 'updated_at')
        fields = ['id', 'name', 'slug','description', 'creator', 'created_at', 'updated_at']

class PostSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    community = serializers.SlugRelatedField(read_only=True, slug_field='slug')

    class Meta:
        model = Post
        read_only_fields = ('id', 'author', 'community', 'created_at', 'updated_at')
        fields = ['id', 'title', 'content', 'community', 'author', 'created_at', 'updated_at']

class SignUpSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {'password': {'write_only': True, 'min_length': 8}}

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            password=validated_data['password']
        )
        return user

class CommentSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)
    post = serializers.PrimaryKeyRelatedField(read_only=True)

    class Meta:
        model = Comment
        read_only_fields = ('id', 'author', 'post', 'created_at', 'updated_at')
        fields = ['id', 'content', 'post', 'author', 'created_at', 'updated_at']

class VoteSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    post = serializers.PrimaryKeyRelatedField(read_only=True)
    
    class Meta:
        model = Vote
        read_only_fields = ('id', 'user', 'post', 'created_at')
        fields = ['id', 'value', 'post', 'user', 'created_at']

class UserProfileSerializer(serializers.ModelSerializer):
    posts = PostSerializer(many=True, read_only=True)
    
    class Meta:
        model = User
        fields = ['username', 'date_joined', 'posts']  
