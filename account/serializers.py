from .models import *
from rest_framework import serializers 
from django.contrib.auth import authenticate



        
class UserSerializer(serializers.ModelSerializer):
     class Meta:
          model = NewUser
          fields = ('nom','prenom','phone','poit','username','email','address','role','post','image', 'agnece')      
# ----------- login ---------- 
class MyTokenObtainPairSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    
    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active and not user.is_blocked:
            user.number_attempt=0
            user.save()
            return user
        
        elif user and user.is_active and user.is_blocked:
            # return Response('message')
            # return Response(serializers.errors)
            raise serializers.ValidationError({'message':'Compte blocké, veillez contacter l\'daministrateur'})
        
        try:
            obj= NewUser.objects.get(phone=data['username'])
            print(obj.number_attempt)
            if obj.number_attempt<5:
                obj.number_attempt +=1
                print(obj.number_attempt)
                obj.save()
                raise serializers.ValidationError({'message':'Compte blocké, veillez contacter l\'daministrateur.'})
            else:
                obj.number_attempt +=1
                print(obj.number_attempt)
                obj.is_blocked=True
                obj.save()
                raise serializers.ValidationError({'message':'Compte blocké, veillez contacter l\'daministrateur.'})
        except:
            raise serializers.ValidationError({'message':'Informations invalides.'}) 
        
      

class RegisterCreateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Createur
        fields = ('nom','prenom','phone','username','email','address','role','post','poit','image','password')
        extra_kawargs = {
              'nom':{ 'required':True,"allow_blank":False},
              'prenom':{ 'required':True,"allow_blank":False},
              'phone':{ 'required':True,"allow_blank":False},
              'username':{ 'required':True,"allow_blank":False},
              'email':{ 'required':True,"allow_blank":False},
              'role': { 'required':True,"allow_blank":False},
              'poit': { 'required':True,"allow_blank":False},
              'image':{ 'required':False,},
              'password':{ 'required':True,"allow_blank":False,'min_lenght':4}
         }  

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = Createur(**validated_data)
        user.set_password(password)
        user.save()
        Profile.objects.create(user=user)  # ✅ création du profil
        return user


class RegisterValidateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Validateur
        fields = ('nom','prenom','phone','username','email','address','role','post','poit','image','password')
        extra_kawargs = {
              'nom':{ 'required':True,"allow_blank":False},
              'prenom':{ 'required':True,"allow_blank":False},
              'phone':{ 'required':True,"allow_blank":False},
              'username':{ 'required':True,"allow_blank":False},
              'email':{ 'required':True,"allow_blank":False},
              'role': { 'required':True,"allow_blank":False},
              'poit': { 'required':True,"allow_blank":False},
              'image':{ 'required':False,},
              'password':{ 'required':True,"allow_blank":False,'min_lenght':4}
         }             

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = Validateur(**validated_data)
        user.set_password(password)
        user.save()
        Profile.objects.create(user=user)  # ✅ création du profil
        return user      