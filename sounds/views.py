from django.shortcuts import render, redirect
from .forms import SoundUploadForm
from .models import SoundRecord
from .utils import process_audio
from incidents.models import Incident

# 🔥 Import ML model
from ml_model.predictor import predict_sound


# 🚀 Upload + ML Prediction
def upload_audio(request):
    if request.method == 'POST':
        form = SoundUploadForm(request.POST, request.FILES)

        if form.is_valid():
            instance = form.save()

            # 🎵 Process audio
            feature, intensity = process_audio(instance.audio_file.path)

            # 🤖 ML Prediction
            try:
                predicted = predict_sound(feature)
                instance.sound_type = predicted
            except Exception as e:
                print("Prediction Error:", e)
                instance.sound_type = "unknown"

            # Save intensity
            instance.intensity = intensity
            instance.save()

            # 🚨 Incident detection
            if instance.sound_type == "crash":
                Incident.objects.create(
                    sound=instance,
                    incident_type="Accident"
                )

    else:
        form = SoundUploadForm()

    return render(request, 'upload.html', {'form': form})


# 📄 View Records
def view_records(request):
    records = SoundRecord.objects.all().order_by('-created_at')
    return render(request, 'records.html', {'records': records})


# ❌ Delete Record
def delete_record(request, id):
    record = SoundRecord.objects.get(id=id)
    record.delete()
    return redirect('view_records')