from django.shortcuts import render, get_object_or_404

from communities.models import Community


def communities(request):
    return render(request, 'communities/index.html')


def community_detail(request, slug):
    community = get_object_or_404(Community, slug=slug)
    posts = community.posts.all().order_by('-created_at')

    context = {
        'community': community,
        'posts': posts,
    }
    return render(request, 'communities/detail.html', context)

