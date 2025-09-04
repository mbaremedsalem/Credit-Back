from django.db import models
from django.contrib.auth.models import PermissionsMixin
from django.contrib.auth.base_user import AbstractBaseUser
from .manager import UserManager
from django.dispatch import receiver
from django.db.models.signals import post_save
import uuid

# Create your models here.


Role = (
    ('Createur', 'Createur'),
    ('Validateur', 'Validateur'),
)

Post = (
    ('Chargé de clientèle', 'Chargé de clientèle'),
    ('Chef agence central', 'Chef agence central'),
    ('Chef de département commercial', 'Chef de département commercial'),
    ('Analyse de Risque', 'Analyse de Risque'),
    ('Directeur Risque', 'Directeur Risque'),
    ('commite', 'commite'),

    ('IT DSI', 'IT DSI'),
    ("Directeur d'Audit", "Directeur d'Audit"),
    ('Directeur Général', 'Directeur Général'),
    ('Directeur Général Adjoint', 'Directeur Général Adjoint'),
    ('Directeur Engagement', 'Directeur Engagement'),


)

POSTE_POINTS = {
    "IT DSI" : 0,
    "Directeur d'Audit" : 0,
    "Directeur Général" : 0,
    "Directeur Général Adjoint" : 0,

    "Chargé de clientèle": 2,
    "Chef agence central": 4,
    "Chef de département commercial": 6,
    # "Directeur Risque": 12,
    "Analyse de Risque": 12,
    # "Directeur Engagement":24
    # "commite": 24
    "Directeur Risque": 24,
    "Directeur Engagement" : 48
}

post_poit = {
    (2, 2),
    (4, 4),
    (6, 6),
    (12, 12),
    (24, 24),
    (48, 48),
    (0,0)
}

Agence =(
    ('00001', '00001'),
    ('00002', '00002'),
)  
def image_uoload_profile(instance,filname):
    imagename,extention =  filname.split(".")
    return "user/%s.%s"%(instance.id,extention)

class NewUser(AbstractBaseUser,PermissionsMixin):
    nom = models.CharField(max_length=50,blank=True)
    prenom = models.CharField(max_length=50,blank=True)
    phone = models.CharField(max_length=16,unique=True)
    username = models.CharField(max_length=16,unique=True,null=True)
    email = models.EmailField(max_length=50,blank=True)
    address = models.CharField(max_length=200,)
    post = models.CharField(max_length=100,choices=Post,null=True,default='Chargé de clientèle')
    poit = models.IntegerField(max_length=100,choices=post_poit,null=True,default=2)
    image=models.ImageField(upload_to=image_uoload_profile ,null=True,blank=True) 
    is_active = models.BooleanField(default=True)
    verified = models.BooleanField(default=False)
    restricted = models.BooleanField(default=False)
    deleted = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    role = models.CharField(max_length=50, choices=Role, null=True, default='Createur')
    is_superuser = models.BooleanField(default=False)
    is_blocked = models.BooleanField(default=False)
    number_attempt= models.IntegerField(default=0)
    plafont = models.DecimalField(max_digits=300,decimal_places=2,default=0)
    agnece = models.CharField(max_length=30, choices=Agence,null=True,default='00001')
    objects = UserManager()

    USERNAME_FIELD = 'username'

    REQUIRED_FIELDS = []

    def __str__(self): 
        return self.username or "N/A"
    
def generate_unique_note_code():
    return str(uuid.uuid4().hex[:6].upper()) 

class Direction(models.Model):
    name = models.CharField(max_length=200,default="",blank=False)  
    code = models.CharField(max_length=100,null=True ,blank=False,default=generate_unique_note_code,editable=False) 
    createedAt = models.DateTimeField(auto_now_add=True,null=True, blank=True,)
    
    def __str__(self):
        return self.name
    

    
#------- createur -------------
class Createur(NewUser):
    direction = models.ForeignKey(Direction, on_delete=models.CASCADE, null=True) 

    def __str__(self): 
        return self.username 
        
#--------Validateur -----------
class Validateur(NewUser):
    direction = models.ForeignKey(Direction, on_delete=models.CASCADE, null=True) 
    def __str__(self): 
        return self.username 
    


class Profile(models.Model):
    user = models.OneToOneField(NewUser, related_name='profile', on_delete=models.CASCADE)
    reset_password_token = models.CharField(max_length=50, default="", blank=True)
    reset_password_expire = models.DateTimeField(null=True, blank=True)

    def __str__(self): 
        return self.user.username 
    
@receiver(post_save, sender=NewUser)
def save_profile(sender, instance, created, **kwargs):
    user = instance
    if created:
        profile = Profile(user=user)
        profile.save()     
