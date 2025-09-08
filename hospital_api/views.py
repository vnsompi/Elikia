from rest_framework import generics
from .serializers import PatientSerializer,PrescriptionSerializer,MedecinSerializer,MedicamentSerializer, MeetingSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from .models import Patient, Medecin,Medicament,Meeting,Prescription
from rest_framework import status


# Create your views here.

# une function simple qui va retourner toutes nos enpoint 
@api_view(['GET'])
def OverView(request):
    return Response({
  "patients": {
     "GET/POST:   patients : voir la liste et ajouter un Patient" ,
     "PUT/DELETE/{id} : patients :  Mettre à jour et Supprimer un Patient",    
  },
  "medecins": {
     "GET /POST :  medecins : voir la liste et ajouter un Medecin",
     "PUT /DELETE/{id} : medecins: Mettre à jour et Supprimer un Medecin ",
  },
  "rendez_vous": {
     "GET /POST : meetings   : voir la liste et ajouter un Rendez-vous",
     "PUT /DELETE : meetings/{id}  : Mettre à jour et Supprimer un Rendez-vous",
  },
  "prescriptions": {
     "GET /POST : prescriptions   : voir la liste et ajouter une Prescription Medicale",
     "PUT /DELETE : prescriptions/{id}  : Mettre à jour et Supprimer une Prescription Medicale ",
  },
  "medicaments": {
        "GET /POST : medicaments  : voir la liste et ajouter un Medicmaent",
     "PUT /DELETE : medicaments/{id}  : Mettre à jour et Supprimer un Medicament ",
  
  }})


    

# POUR LE PATEINT 
class PatientListCreateView(generics.ListCreateAPIView):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer

class RetrieveUpdateDestroyViewPatient(generics.RetrieveUpdateDestroyAPIView):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
        
# POUR LE MEDECIN

class MedecinListCreateView(generics.ListCreateAPIView):
    queryset = Medecin.objects.all()
    serializer_class = MedecinSerializer
    
class RetrieveUpdateDestroyViewMedecin(generics.RetrieveUpdateDestroyAPIView):
    queryset = Medecin.objects.all()
    serializer_class = MedecinSerializer

# POUR LE MEDICMAENTS

class MedicamentsListCreateView(generics.ListCreateAPIView):
    queryset = Medicament.objects.all()
    serializer_class = MedicamentSerializer
      
class RetrieveUpdateDestroyViewMedicaments(generics.RetrieveUpdateDestroyAPIView):
    queryset = Medicament.objects.all()
    serializer_class = MedicamentSerializer


# POUR LA PRESCRITION

class PrescriptionListCreateView(generics.ListCreateAPIView):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer
      
class RetrieveUpdateDestroyViewPrescription(generics.RetrieveUpdateDestroyAPIView):
    queryset = Prescription.objects.all()
    serializer_class = PrescriptionSerializer



# POUR LE RENDEZ VOUS 

class MeetingListCreateView(generics.ListCreateAPIView):
    queryset = Meeting.objects.all()
    serializer_class = MeetingSerializer
      
class RetrieveUpdateDestroyViewMeeting(generics.RetrieveUpdateDestroyAPIView):
    queryset = Meeting.objects.all()
    serializer_class = MeetingSerializer


        












