from rest_framework import serializers
from .models import *
class ApiSerializer(serializers.Serializer):
    year = serializers.IntegerField()
    repo_count = serializers.IntegerField()
    language__name = serializers.CharField()