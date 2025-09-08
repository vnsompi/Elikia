from django.db import models

# Create your models here.


class Patient(models.Model):

    class Meta:
        verbose_name = "Patient"
        verbose_name_plural = "Patients"

    SEXE_CHOICES = [
    ('M', 'Masculin'),
    ('F', 'Féminin'),
    ('A', 'Autre'),
]
    NATIONALITES_CHOICES = [
    ('FR', 'Français'),
    ('CD', 'Congolais'),
    ('CM', 'Camerounais'),
    ('CI', 'Ivoirien'),
    ('SN', 'Sénégalais'),
    ('DZ', 'Algérien'),
    ('MA', 'Marocain'),
    ('TN', 'Tunisien'),
    ('US', 'Américain'),
    ('GB', 'Britannique'),
    ('DE', 'Allemand'),
    ('IT', 'Italien'),
    ('ES', 'Espagnol'),
    ('CN', 'Chinois'),
    ('JP', 'Japonais'),
    ('IN', 'Indien'),
    ('BR', 'Brésilien'),
    ('RU', 'Russe'),
    ('ZA', 'Sud-Africain'),
    ('CA', 'Canadien'),
]


    name = models.CharField(max_length=255)
    age = models.IntegerField()
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES)
    adress= models.TextField()
    num_tel = models.IntegerField()
    email = models.EmailField(max_length=254, unique=True)
    nationalite = models.CharField(max_length=100, choices=NATIONALITES_CHOICES)
    photo_profil = models.ImageField(upload_to='photos_profils/',
        null=True,
        blank=True,
        verbose_name="Photo de profil")

    def __str__(self):
        return self.name
    

# la class de Medecin 

class Medecin(models.Model):
    
    class Meta:
        verbose_name = "Medecin"
        verbose_name_plural = "Medecins"

    LANGUES_CHOICES = [
    ('FR', 'Français'),
    ('EN', 'Anglais'),
    ('SW', 'Swahili'),
    ('LN', 'Lingala'),
    ('PT', 'Portugais'),
    ('ES', 'Espagnol'),
    ('AR', 'Arabe'),
    ('ZH', 'Chinois'),
    ('RU', 'Russe'),
    ('DE', 'Allemand'),
    ('IT', 'Italien'),
    ('HA', 'Haoussa'),
    ('YO', 'Yoruba'),
    ('KI', 'Kikongo'),
    ('KG', 'Kiganda'),
]
    
    SPECIALITES_CHOICES = [
    ('GP', 'Médecin généraliste'),
    ('CD', 'Cardiologue'),
    ('NE', 'Neurologue'),
    ('PD', 'Pédiatre'),
    ('GY', 'Gynécologue'),
    ('OR', 'ORL (Oto-Rhino-Laryngologiste)'),
    ('DE', 'Dermatologue'),
    ('PS', 'Psychiatre'),
    ('PY', 'Psychologue'),
    ('CH', 'Chirurgien'),
    ('AN', 'Anesthésiste'),
    ('RA', 'Radiologue'),
    ('EN', 'Endocrinologue'),
    ('GA', 'Gastro-entérologue'),
    ('HE', 'Hématologue'),
    ('ON', 'Oncologue'),
    ('OP', 'Ophtalmologue'),
    ('UR', 'Urologue'),
    ('NEP', 'Néphrologue'),
    ('RH', 'Rhumatologue'),
    ('ID', 'Infectiologue'),
    ('PU', 'Pneumologue'),
]



    matricule = models.IntegerField()
    name = models.CharField(max_length=100)
    specialite = models.CharField(max_length=10, choices=SPECIALITES_CHOICES)
    email = models.EmailField(max_length=254, unique=True)
    num_tel = models.IntegerField()
    adress_cabinet= models.TextField()
    profil = models.ImageField(upload_to='photos_profils/',
        null=True,
        blank=True,
        verbose_name="Photo de profil")
    disponibilite = models.BooleanField(default=False)
    langue_parlee = models.CharField(max_length=2, choices= LANGUES_CHOICES)
    date_inscription = models.DateField(auto_now_add=True)


    def __str__(self):
        return self.name
    

# class rendez vous 

class Meeting(models.Model):

    class Meta:
        verbose_name = "Meeting"
        verbose_name_plural = 'Meetings'

  
    
    JOURS_CHOICES = [
    ('LUN', 'Lundi'),
    ('MAR', 'Mardi'),
    ('MER', 'Mercredi'),
    ('JEU', 'Jeudi'),
    ('VEN', 'Vendredi'),
    ('SAM', 'Samedi'),
    ('DIM', 'Dimanche'),
]


    day  = models.CharField(max_length=4, choices= JOURS_CHOICES)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    medecin = models.ForeignKey(Medecin , on_delete=models.CASCADE)
    meeting_datetime = models.DateTimeField()
    during = models.TimeField()

    def __str__(self):
     return  self.day

    
# class Medicament 

class Medicament(models.Model):
   
        FORME_CHOICES = [
            ('CP', 'Comprimé'),
            ('SI', 'Sirop'),
            ('INJ', 'Injection'),
            ('CRE', 'Crème'),
            ('GEL', 'Gel'),
            ('SUP', 'Suppositoire'),
            ('PDR', 'Poudre'),
            ('SOL', 'Solution'),
            ('CAP', 'Capsule'),
            ('SPR', 'Spray'),
            ('COL', 'Collyre'),
    ]
    
        nom_commerciale = models.CharField(max_length=50)
        forme = models.CharField(max_length=7, choices=FORME_CHOICES)
        prix = models.IntegerField()
        patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="Medicament")
        medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE)

        class Meta:

            verbose_name = 'Medicament'
            verbose_name_plural = 'Medicaments'



# class prescription

class Prescription(models.Model):
     
     class Meta :
         verbose_name =  "Prescription"
         verbose_name_plural = 'Prescriptions'
     
     DIAGNOSTIC_CHOICES = [
    ('HTA', 'Hypertension artérielle'),
    ('DBT2', 'Diabète de type 2'),
    ('ASTH', 'Asthme'),
    ('GRP', 'Grippe saisonnière'),
    ('COVID', 'COVID-19'),
    ('INFURI', 'Infection urinaire'),
    ('ANG', 'Angine bactérienne'),
    ('GAST', 'Gastrite'),
    ('ALL', 'Allergie respiratoire'),
    ('DERM', 'Dermatite'),
    ('MALNUT', 'Malnutrition'),
    ('ANEM', 'Anémie'),
    ('PALU', 'Paludisme'),
    ('TUB', 'Tuberculose'),
    ('VIH', 'VIH/SIDA'),
    ('ARTH', 'Arthrite'),
    ('LOMB', 'Lombalgie'),
    ('OTIT', 'Otite'),
    ('RHIN', 'Rhinite allergique'),
    ('CONJ', 'Conjonctivite'),
]

     name = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="Prescription" )
     date_prescription = models.DateField()
     diagnostics = models.CharField(max_length= 9, choices=DIAGNOSTIC_CHOICES)
     general_instr = models.TextField()
     medecins = models.ManyToManyField(Medecin)
     document_associe = models.FileField(upload_to='documents/')
     nmbre_renouvellable = models.IntegerField()
     date_expiration = models.DateField()

     def __str__(self):
        return f"Prescription de {self.name}"




