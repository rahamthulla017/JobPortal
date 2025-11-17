from django.db import models
from jobs.models import Job
from accounts.models import User

class Application(models.Model):
    STATUS_CHOICES = (("pending", "Pending"), ("accepted", "Accepted"), ("rejected", "Rejected"), ("interview", "Interview Scheduled"))
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name="applications")
    applicant = models.ForeignKey(User, on_delete=models.CASCADE, related_name="applications")
    resume_link = models.URLField()
    cover_letter = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.applicant.username} - {self.job.title}"

    class Meta:
        unique_together = ("job", "applicant")
        ordering = ["-applied_at"]
