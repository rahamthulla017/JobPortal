from rest_framework import serializers
from jobs.models import Job

class JobSerializer(serializers.ModelSerializer):
    posted_by_username = serializers.CharField(source="posted_by.username", read_only=True)

    class Meta:
        model = Job
        fields = ("id", "title", "description", "salary", "location", "job_type", "posted_by_username", "created_at", "is_active")

class JobDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Job
        fields = ("id", "title", "description", "salary", "location", "job_type", "is_active", "created_at")
