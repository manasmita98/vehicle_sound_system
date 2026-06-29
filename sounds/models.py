

# Create your models here.
from django.db import models

class SoundRecord(models.Model):
    audio_file = models.FileField(upload_to='audio/')
    sound_type = models.CharField(max_length=20, blank=True)
    intensity = models.FloatField(null=True, blank=True)
    location = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.sound_type or "Unknown"