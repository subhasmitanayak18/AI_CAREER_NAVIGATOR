from django.db import models

class ResumeAnalysis(models.Model):
    resume = models.FileField(upload_to='resumes/')
    role = models.CharField(max_length=100)
    score = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.role} - {self.created_at}"