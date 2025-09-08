from django.urls import path
from hospital_api import views
from .views import (
   
    
    MedecinListCreateView,
    MedicamentsListCreateView,
    MeetingListCreateView,
    PatientListCreateView,
    PrescriptionListCreateView,
     RetrieveUpdateDestroyViewPatient,
     RetrieveUpdateDestroyViewMedecin,
     RetrieveUpdateDestroyViewMedicaments,
     RetrieveUpdateDestroyViewPrescription,
     RetrieveUpdateDestroyViewMeeting
)

urlpatterns = [

    path('', views.OverView, name='OverView_endpoints'),
    path('patients/', PatientListCreateView.as_view(), name='List de Patients'),
    path('patients/<int:pk>/', RetrieveUpdateDestroyViewPatient.as_view(), name='Detail du patient'),


    path('medecins/', MedecinListCreateView.as_view(), name='Liste de Medecins'),
    path('medecins/<int:pk>/', RetrieveUpdateDestroyViewMedecin.as_view(), name='Deatil du Medecin'),


    path('medicaments/', MedicamentsListCreateView.as_view(), name='Liste de Medicament'),
    path('medicaments/<int:pk>/', RetrieveUpdateDestroyViewMedicaments.as_view(), name='Detail du Medicmaent '),


    path('prescriptions/', PrescriptionListCreateView.as_view(), name='Liste de Prescription'),
    path('prescriptions/<int:pk>/', RetrieveUpdateDestroyViewPrescription.as_view(), name='Detail de la Prescription'),


    path('meetings/', MeetingListCreateView.as_view(), name='Liste des Rendez-vous'),
    path('meetings/<int:pk>/', RetrieveUpdateDestroyViewMeeting.as_view(), name='Info sur le Rende-vous'),


    
]