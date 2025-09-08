from rest_framework import serializers
from .models import *


class PatientSerializer(serializers.ModelSerializer):

    class Meta:
        model = Patient
        fields = [
             
            'name',
            'age',
            'sexe',
            'adress',
            'num_tel',
            'email',
            'nationalite',
            'photo_profil'
        ]
        
class MedecinSerializer(serializers.ModelSerializer):

    class Meta:
        model = Medecin
        fields = [
            
            'matricule',
            'name',
            'specialite',
            'email',
            'num_tel',
            'adress_cabinet',
            'profil',
            'disponibilite',
            'langue_parlee',
            'date_inscription'
        ]
class MedicamentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Medicament
        fields = [
           
            'nom_commerciale',
            'forme',
            'prix',
            'patient',
            'medecin'
        ]
class PrescriptionSerializer(serializers.ModelSerializer):
     medecins = serializers.StringRelatedField(many=True)
     medicaments = serializers.StringRelatedField(many=True)

     class Meta:
        model = Prescription
        fields = [
            
            'name',
            'medecins',
            'date_prescription',
            'diagnostics',
            'general_instr',
            'medicament',
            'document_associe',
            'nmbre_renouvellable',
            'date_expiration']
        

class MeetingSerializer(serializers.ModelSerializer):

    class Meta:
        model = Meeting
        fields = [
              
            'day',
            'patient',
            'medecin',
            'meeting_datetime',
            'during'
        ]
