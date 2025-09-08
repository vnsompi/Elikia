from django.urls import path
from hospital_api import views
from .views import *


urlpatterns = [

    path('', views.OverView, name='OverView_endpoints'),
    path('patients/', PatientList.as_view(), name='patient-list'),
    path('patient/<int:pk>/', PatientDetail.as_view(), name='patient-list'),

    path('medecins/', MedecinList.as_view(), name='patient-list'),
    path('medecin/<int:pk>/', MedecinDetail.as_view(), name='patient-list'),

    path('meetings/', MeetingList.as_view(), name='patient-list'),
    path('meeting/<int:pk>/', PrescriptionDetail.as_view(), name='patient-list'),

    path('prescriptions/', PrescriptionDetail.as_view(), name='patient-list'),
    path('prescription/<int:pk>/', PrescriptionDetail.as_view(), name='patient-list'),

    path('medicaments/', MedicamentList.as_view(), name='patient-list'),
    path('medicament/<int:pk>/', MedicamentDetail.as_view(), name='patient-list'),  



    
]