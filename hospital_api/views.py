from django.shortcuts import render
from .serializers import PatientSerializer,PrescriptionSerializer,MedecinSerializer,MedicamentSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.views import APIView
from .models import Patient


# Create your views here.

# une function simple qui va retourner toutes nos enpoint 
@api_view(['GET'])
def OverView(request):
    return Response({
  "patients": {
    "list": "GET /patientsList",
    "detail": "GET /patients/{id}",
    "create": "POST /patients",
    "update": "PUT /patients/{id}",
    "delete": "DELETE /patients/{id}"
  },
  "medecins": {
    "list": "GET /medecins",
    "detail": "GET /medecins/{id}",
    "create": "POST /medecins",
    "update": "PUT /medecins/{id}",
    "delete": "DELETE /medecins/{id}"
  },
  "rendez_vous": {
    "list": "GET /rendezvous",
    "detail": "GET /rendezvous/{id}",
    "create": "POST /rendezvous",
    "update": "PUT /rendezvous/{id}",
    "delete": "DELETE /rendezvous/{id}",
    "by_patient": "GET /patients/{id}/rendezvous"
  },
  "prescriptions": {
    "list": "GET /prescriptions",
    "detail": "GET /prescriptions/{id}",
    "create": "POST /prescriptions",
    "update": "PUT /prescriptions/{id}",
    "delete": "DELETE /prescriptions/{id}",
    "by_patient": "GET /patients/{id}/prescriptions"
  },
  "medicaments": {
    "list": "GET /medicaments",
    "detail": "GET /medicaments/{id}",
    "create": "POST /medicaments",
    "update": "PUT /medicaments/{id}",
    "delete": "DELETE /medicaments/{id}"
  }})



# une fonction qui retourner la listes des patiens et leurs informaations 
class PatientListView(APIView):
    def get(self, request, format=None):
        patient = Patient.objects.all()
        serializer = PatientSerializer(patient, many=True)
        return Response(serializer.data)
    





# cree une function qui va cree && mettre a jour le patient 
# l'autre qui va retourner un patient && le supprimer 


