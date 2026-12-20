from rest_framework import generics

from communities.models import Community
from .serializers import CommunitySerializer

class CommunityListView(generics.ListAPIView):
    queryset = Community.objects.all()
    serializer_class = CommunitySerializer
