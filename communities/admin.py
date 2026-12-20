from django.contrib import admin

# Register your models here.
from .models import Community, Membership, Post, Comment, Vote

@admin.register(Community)
class CommunityAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'creator', 'created_at', 'updated_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'description', 'creator__username')
    list_filter = ('created_at', 'updated_at')

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'community', 'author', 'created_at', 'updated_at')
    search_fields = ('title', 'content', 'author__username', 'community__name')
    list_filter = ('created_at', 'updated_at', 'community')

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('post', 'author', 'created_at', 'updated_at', 'content')
    search_fields = ('content', 'author__username', 'post__title')
    list_filter = ('created_at', 'updated_at', 'post__community')

    def __str__(self):
        return f'Comment by {self.author.username} on {self.post.title}: {self.content[:30]}'
    
@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    list_display = ('post', 'user', 'value', 'created_at')
    search_fields = ('post__title', 'user__username', )
    list_filter = ('value', 'created_at', 'post__community')

@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ('user', 'community', 'joined_at')
    search_fields = ('user__username', 'community__name')
    list_filter = ('joined_at', 'community')