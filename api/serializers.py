from rest_framework import serializers

from communities.models import Community

class CommunitySerializer(serializers.ModelSerializer):
    creator = serializers.StringRelatedField(read_only=True)
   
    class Meta:
        model = Community
        read_only_fields = ('id', 'creator', 'created_at', 'updated_at')
        fields = ['id', 'name', 'slug','description', 'creator', 'created_at', 'updated_at']