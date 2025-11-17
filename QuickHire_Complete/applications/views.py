from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from applications.models import Application
from applications.serializers import ApplicationSerializer

class ApplicationViewSet(viewsets.ModelViewSet):
    serializer_class = ApplicationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Application.objects.all()

    def perform_create(self, serializer):
        serializer.save(applicant=self.request.user)
