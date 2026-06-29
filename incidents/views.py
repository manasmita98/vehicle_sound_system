

# Create your views here.
from django.shortcuts import render
from .models import Incident

def view_incidents(request):
    incidents = Incident.objects.select_related('sound').all().order_by('-created_at')

    return render(request, 'incidents.html', {'incidents': incidents})