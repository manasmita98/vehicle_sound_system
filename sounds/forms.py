from django import forms
from .models import SoundRecord

class SoundUploadForm(forms.ModelForm):
    class Meta:
        model = SoundRecord
        fields = ['audio_file', 'location']