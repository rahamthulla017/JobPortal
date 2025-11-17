from rest_framework import serializers
from applications.models import Application

class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ("id", "job", "applicant", "resume_link", "cover_letter", "status", "applied_at")
