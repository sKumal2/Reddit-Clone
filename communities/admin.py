from django.contrib import admin

# Register your models here.
from .models import Community, Post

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

