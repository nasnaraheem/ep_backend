from django.db import models
from assessment.models import Assessment
from accounts.models import User

# Create your models here.
class Submission(models.Model):

    assesment=models.ForeignKey(Assessment,on_delete=models.CASCADE)
    atudent=models.ForeignKey(User,on_delete=models.CASCADE,related_name="student")
