from rest_framework import serializers
from .models import *




        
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
    medecin = MedecinSerializer(read_only=True)
    patient = serializers.StringRelatedField()
    medecin = serializers.StringRelatedField()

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
     medecins = MedecinSerializer(many=True, read_only=True)
     medecins = serializers.StringRelatedField(many=True)
     medicaments = serializers.StringRelatedField(many=True)

     class Meta:
        model = Prescription

        fields = [
            'medecins',
            'date_prescription',
            'diagnostics',
             'medicaments',
            'document_associe',
            'nmbre_renouvellable',
            'date_expiration']
        

class MeetingSerializer(serializers.ModelSerializer):
    medecin = MedecinSerializer(read_only=True)
    patient = serializers.StringRelatedField()

    class Meta:
        model = Meeting
        fields = [
              
            'day',
            'patient',
            'medecin',
            'meeting_datetime',
            'during'
        ]


class PatientSerializer(serializers.ModelSerializer):
    # ça c'est pour qu'il puisse s'afficher comme information plus clair 
    medecins = MedecinSerializer(many=True, read_only=True)
    prescriptions = PrescriptionSerializer(many=True, read_only=True)
    medicaments = MedicamentSerializer(source='medicament_set', many=True, read_only=True)
    meetings = MeetingSerializer(source='meeting_set', many=True, read_only=True)




    class Meta:
        model = Patient
        fields = [
             'id',
            'name',
            'age',
            'sexe',
            'adress',
            'num_tel',
            'email',
            'nationalite',
            'photo_profil',
            'medecins',
            'prescriptions',
            'medicaments',
            'meetings',
        ]