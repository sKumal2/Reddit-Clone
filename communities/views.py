from django.shortcuts import render, get_object_or_404

from communities.models import Community


def communities(request):
    communities = Community.objects.all().order_by('name')
    return render(request, 'communities/index.html', {'communities': communities})


def community_detail(request, slug):
    community = get_object_or_404(Community, slug=slug)
    posts = community.posts.all().order_by('-created_at')

    context = {
        'community': community,
        'posts': posts,
    }
    return render(request, 'communities/detail.html', context)

