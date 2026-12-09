from django.db import models
from assessment.models import Assessment
from accounts.models import User

# Create your models here.
class Submission(models.Model):

    assessment=models.ForeignKey(Assessment,on_delete=models.CASCADE,related_name="submission")
    student=models.ForeignKey(User,on_delete=models.CASCADE,related_name="submission")
    STATUS_CHOICES = (
        ('started', 'Started'),
    ('completed', 'Completed'),
    )
    status=models.CharField(max_length=100,choices=STATUS_CHOICES,default="started")

    started_at = models.DateTimeField(auto_now_add=True)

    submitted_at = models.DateTimeField(null=True, blank=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['student', 'assessment'],
                name='unique_student_assessment_submission'
            )
        ]

    def __str__(self):
        return f"{self.student.username} - {self.assessment.title}"
    
