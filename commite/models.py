from django.db import models
from account.models import *
import os
import uuid
from django.utils import timezone
from account.models import *
from django.core.mail import send_mail
from django.contrib.auth import get_user_model
# -------- models.py --------
class Client(models.Model):
    client_code = models.CharField(max_length=20, unique=True)
    identifiant = models.CharField(max_length=20, null=True)
    pays_naissance = models.CharField(max_length=100, null=True)
    # date_naissance = models.DateField()
    date_naissance = models.DateField(blank=True, null=True)     

    nom = models.CharField(max_length=255, null=True)
    prenom = models.CharField(max_length=255, null=True)
    tel = models.CharField(max_length=20, null=True)
    sexe = models.CharField(max_length=10, null=True)
    type_document = models.CharField(max_length=10, null=True)
    # date_expiration = models.DateField()
    date_expiration = models.DateField(blank=True, null=True)     
    date_creation = models.DateField(blank=True, null=True)     
    nni = models.CharField(max_length=20, null=True)
    # date_creation = models.DateField()
    agence = models.CharField(max_length=20, null=True)
    type_client = models.CharField(max_length=50, null=True)
    NIF = models.TextField(blank=True, null=True)
    Address = models.TextField(blank=True, null=True)
    def __str__(self): 
        return self.client_code 


class Credit(models.Model):
    STATUT_CHOICES = [
        ('EN_COURS', 'En cours'),
        ('VALIDÉ', 'Validé'),
        ('REJETÉ', 'Rejeté'),
    ]
    TYPE_DOSSIER = [
        ('Particulier', 'Particulier'),
        ('Entreprise', 'Entreprise'),
    ]
    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='credits')
    montant = models.DecimalField(max_digits=12, decimal_places=2)
    duree = models.IntegerField()  # en mois
    avis = models.CharField(max_length=500)
    memo = models.CharField(max_length=500)
    date_demande = models.DateTimeField(auto_now_add=True)
    reference = models.CharField(max_length=100, unique=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUT_CHOICES, default='EN_COURS')
    points_valides = models.IntegerField(default=0)
    motif_rejet = models.TextField(blank=True, null=True)
    date_rejet = models.DateTimeField(blank=True, null=True)  # ← champ ajouté
    agence = models.CharField(max_length=50)
    type_credit = models.CharField(max_length=50)
    nature_credit = models.CharField(max_length=50)
   

    type_dossier = models.CharField(max_length=20, choices=TYPE_DOSSIER, default='Particulier')

    def save(self, *args, **kwargs):
        if self.status == 'REJETÉ' and not self.date_rejet:
            self.date_rejet = timezone.now()
        elif self.status != 'REJETÉ':
            self.date_rejet = None

        if not self.reference:
            date_str = timezone.now().strftime('%Y%m%d%H%M%S')
            self.reference = f"CRD-{date_str}-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)

    def __str__(self):
        return str(self.client)  


class Document(models.Model):
    credit = models.ForeignKey(Credit, on_delete=models.CASCADE, related_name='documents')
    fichier = models.FileField(upload_to='documents/')
    type_document = models.CharField(max_length=100)
    createur = models.ForeignKey(NewUser, on_delete=models.CASCADE, related_name='createuro')
    date_creation = models.DateTimeField(auto_now_add=True) 

    def __str__(self): 
        return str(self.credit.client)+" | "+self.type_document+ " | creer par "+str(self.createur) + " a la date : "+str(self.date_creation)


def get_next_poste(current_poste):
    current_points = POSTE_POINTS.get(current_poste)
    if current_points is None:
        return None

    for poste, points in sorted(POSTE_POINTS.items(), key=lambda x: x[1]):
        if points > current_points:
            return poste
    return None  # Aucun suivant, donc validé final

User = get_user_model()

class ValidationCredit(models.Model):
    TYPE_CREDIT = [
        ('Validé', 'Validé'),
        ('Rejeté', 'Rejeté'),
        ('Créé', 'Créé')
    ]
    credit = models.ForeignKey(Credit, on_delete=models.CASCADE, related_name='validations')
    validateur = models.ForeignKey(NewUser, on_delete=models.CASCADE)
    date_validation = models.DateTimeField(null=True, blank=True)
    date_creation = models.DateTimeField(null=True, blank=True)
    date_rejet = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=TYPE_CREDIT)
    

    points = models.IntegerField()
    motiv = models.CharField(max_length=100)
    memo = models.CharField(max_length=100)
    poste = models.CharField(max_length=100)

    
    class Meta:
        pass




    def __str__(self):
        return f"{self.validateur.username} → {self.credit.reference} ({self.points} pts)"



class TypeUploadFile(models.Model):
    TYPE_CHOICES = [
        ('entreprise', 'Entreprise'),
        ('particulier', 'Particulier'),
    ]
    
    nom = models.CharField(max_length=100)  
    value = models.CharField(max_length=100)  
    label = models.TextField() 
    type_client = models.CharField(max_length=20, choices=TYPE_CHOICES)

    def __str__(self):
        return f"{self.nom} ({self.type_client})"



class Notification(models.Model):
    user = models.ForeignKey(NewUser, on_delete=models.CASCADE, related_name='notifications')
    message = models.TextField()
    objet = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)
    lu = models.BooleanField(default=False)

    def __str__(self):
        return f"notification {self.message} [{self.date_created}]"
