from django.contrib import admin

# Register your models here.
from incidents.models import *

admin.site.register(Incident)