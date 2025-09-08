from django.http import Http404
from django.shortcuts import render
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
    "list": "GET /patients",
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



# une fonction qui retourner tout les endpoints du project 
class ListView(APIView):
    def get(self):
        listTable = list.objects.all()
        serializer = PatientSerializer(listTable, many=True)
        return Response(serializer.data)
    

# retourner la liste des Patient

class PatientList(APIView):
    def get(self, request):
        patients = Patient.objects.all()
        serializer = PatientSerializer(patients, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PatientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PatientDetail(APIView):
    def get_object(self, pk):
        try:
            return Patient.objects.get(pk=pk)
        except Patient.DoesNotExist:
            raise Http404

    def put(self, request, pk):
        patient = self.get_object(pk)
        serializer = PatientSerializer(patient, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        patient = self.get_object(pk)
        patient.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

        


# pour le medecin


class MedecinList(APIView):
    def get(self, request):
        medecin = Medecin.objects.all()
        serializer = MedecinSerializer(medecin, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MedecinSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MedecinDetail(APIView):
    def get_object(self, pk):
        try:
            return Medecin.objects.get(pk=pk)
        except Medecin.DoesNotExist:
            raise Http404

    def put(self, request, pk):
        medecin = self.get_object(pk)
        serializer = MedecinSerializer(medecin, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self,pk):
        medecin = self.get_object(pk)
        medecin.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    

# pour le medicament 
class MedicamentList(APIView):
    def get(self, request):
        medicament = Medicament.objects.all()
        serializer = MedicamentSerializer(medicament, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MedicamentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MedicamentDetail(APIView):
    def get_object(self, pk):
        try:
            return Medicament.objects.get(pk=pk)
        except Medicament.DoesNotExist:
            raise Http404

    def put(self, request, pk):
        medicament = self.get_object(pk)
        serializer = MedicamentDetail(medicament, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        medicament = self.get_object(pk)
        medicament.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    


# pour les prescriptions medicale 
class PrescriptionList(APIView):
    def get(self, request):
        pres = Prescription.objects.all()
        serializer = PatientSerializer(pres, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PrescriptionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PrescriptionDetail(APIView):
    def get_object(self, pk):
        try:
            return Prescription.objects.get(pk=pk)
        except Prescription.DoesNotExist:
            raise Http404

    def put(self, request, pk):
        pres = self.get_object(pk)
        serializer = PrescriptionSerializer(pres, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, pk):
        pres = self.get_object(pk)
        pres.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

        

        
#  pour les rendez _ vous 
class MeetingList(APIView):
    def get(self, request):
        met = Meeting.objects.all()
        serializer = MeetingSerializer(met, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MeetingSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class MeetingDetail(APIView):
    def get_object(self, pk):
        try:
            return Meeting.objects.get(pk=pk)
        except Meeting.DoesNotExist:
            raise Http404

    def put(self, request, pk):
        met = self.get_object(pk)
        serializer = MeetingSerializer(met, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):  # ✅ correction ici
        met = self.get_object(pk)
        met.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

        











