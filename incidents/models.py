

# Create your models here.
from django.db import models
from sounds.models import SoundRecord

class Incident(models.Model):
    sound = models.ForeignKey(SoundRecord, on_delete=models.CASCADE)
    incident_type = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.incident_type