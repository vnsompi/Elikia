from django.contrib import admin
from .models import *

# Register your models here.

admin.site.register(Patient)
admin.site.register(Medecin)
admin.site.register(Medicament)
admin.site.register(Meeting)
admin.site.register(Prescription)
