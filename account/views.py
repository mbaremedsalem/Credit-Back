from django.shortcuts import get_object_or_404
from rest_framework.exceptions import ValidationError,APIException
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.decorators import api_view,permission_classes
from django.contrib.auth.hashers import make_password
from rest_framework.permissions import IsAuthenticated
from django.utils.crypto import get_random_string
from datetime import datetime, timedelta
from utils.helpers import get_current_host
from django.core.mail import send_mail
from .models import *
from .serializers import *
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import make_password, check_password

# Create your views here.

User = get_user_model()

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def change_password(request):
    user = request.user
    data = request.data

    # Vérifier que tous les champs requis sont présents
    required_fields = ['old_password', 'new_password', 'confirm_password']
    if not all(field in data for field in required_fields):
        return Response(
            {'error': 'Tous les champs sont requis: old_password, new_password, confirm_password'},
            status=status.HTTP_400_BAD_REQUEST
        )

    old_password = data['old_password']
    new_password = data['new_password']
    confirm_password = data['confirm_password']

    # 1. Vérifier que l'ancien mot de passe est correct
    if not check_password(old_password, user.password):
        return Response(
            {'error': 'Ancien mot de passe incorrect'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # 2. Vérifier que les nouveaux mots de passe correspondent
    if new_password != confirm_password:
        return Response(
            {'error': 'Les nouveaux mots de passe ne correspondent pas'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # 3. Vérifier que le nouveau mot de passe est différent de l'ancien
    if old_password == new_password:
        return Response(
            {'error': 'Le nouveau mot de passe doit être différent de l\'ancien'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # 4. Valider la complexité du nouveau mot de passe
    if len(new_password) < 8:
        return Response(
            {'error': 'Le mot de passe doit contenir au moins 8 caractères'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Tout est valide, procéder au changement
    try:
        user.password = make_password(new_password)
        user.save()
        
        # Optionnel: Invalider les tokens existants si vous utilisez JWT
        # from rest_framework_simplejwt.tokens import RefreshToken
        # RefreshToken.for_user(user).blacklist()
        
        return Response(
            {'success': 'Mot de passe changé avec succès'},
            status=status.HTTP_200_OK
        )
    except Exception as e:
        return Response(
            {'error': f'Erreur lors du changement: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )




class InvalidInformationException(APIException):
    status_code = 400
    default_detail = 'Informations invalides'

class MytokenManager(TokenObtainPairView):
    serializer_class = MyTokenObtainPairSerializer
    
    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except ValidationError as e:
            return Response({
            'message': 'Information invalide',
            'status':status.HTTP_400_BAD_REQUEST, 
        })

        user = serializer.validated_data
        refresh = RefreshToken.for_user(user)

        return Response({
            'message': 'login success',
            'id':user.id,
            'status':status.HTTP_200_OK, 
            'role':user.role,
            'post':user.post,
            'poit':user.poit,
            'nom':user.nom,
            'agence':user.agnece,
            'access': str(refresh.access_token),
            'refresh_token': str(refresh),  
        })
        

# class register(TokenObtainPairView):
#     serializer_classes = {
#         'Createur': RegisterCreateurSerializer,
#         'Validateur': RegisterValidateurSerializer,
#     }

#     def get_serializer_class(self):
#         role = self.request.data.get('role', False)
#         serializer_class = self.serializer_classes.get(role)
#         return serializer_class

#     def post(self, request, *args, **kwargs):
#         username = request.data.get('username', False)
#         password = request.data.get('password', False)
#         role = request.data.get('role', False)
        
#         if username and password and role:
#             serializer_class = self.get_serializer_class()
#             if serializer_class is None:
#                 return Response({'status': status.HTTP_400_BAD_REQUEST, 'Message': 'Invalid role'})

#             serializer = serializer_class(data=request.data)
#             serializer.is_valid(raise_exception=True)

#             try:
#                 user = serializer.save()
#                 user.set_password(password)
#                 user.save()
#                 refresh = RefreshToken.for_user(user)

#                 return Response({'message': 'User Registered'},status=status.HTTP_201_CREATED)
#             except:
#                 return Response({'status': status.HTTP_400_BAD_REQUEST, 'Message': 'Bad request'})

#         return Response({'status': status.HTTP_400_BAD_REQUEST, 'Message': 'Envoyez le numéro de telephone exist'})    

from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from rest_framework_simplejwt.tokens import RefreshToken

class register(TokenObtainPairView):
    serializer_classes = {
        'Createur': RegisterCreateurSerializer,
        'Validateur': RegisterValidateurSerializer,
    }

    seria_agence = {
        "00001" : "00001", 
        "00002" : "00002"
    }

    def get_serializer_class(self, role):
        return self.serializer_classes.get(role)
    def get_agence(self, agence):
        return self.seria_agence.get(agence)
    
    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')
        role = request.data.get('role')
        agence = request.data.get('agence')

        if not all([username, password, role, agence]):
            return Response(
                {'status': status.HTTP_400_BAD_REQUEST, 'message': 'Veuillez fournir username, password, role, et agence.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer_class = self.get_serializer_class(role)
        serializer_agence = self.get_agence(agence)
        if not serializer_class:
            return Response(
                {'status': status.HTTP_400_BAD_REQUEST, 'message': 'Rôle invalide.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        elif not serializer_agence:
            return Response(
                {'status': status.HTTP_400_BAD_REQUEST, 'message': 'Agence invalide.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = serializer_class(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            user.set_password(password)
            user.agnece = agence  # ← on assigne ici l’agence
            user.save()

            refresh = RefreshToken.for_user(user)
            return Response({
                'message': 'Utilisateur enregistré avec succès.',
                'refresh': str(refresh),
                'access': str(refresh.access_token)
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    user = UserSerializer(request.user)
    return Response(user.data)    


# @api_view(['GET'])
# # @permission_classes([IsAuthenticated])
# def getAllUsers(request):

#     user = UserSerializer(request.user)
#     return Response(user.data)  
  
# @api_view(['GET'])
# @permission_classes([IsAuthenticated])  
# def getAllUsers(request):
#     user_name = request.query_params.get('username')
#     users= NewUser.objects.all()
#     if user_name:
#         users = users.filter(username=user_name)
#     # users= NewUser.objects.all()

#     serializers = UserSerializer(users, many=True)
#     return Response(serializers.data)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def getAllUsers(request):
    user_name = request.query_params.get('username')

    if not user_name:
        return Response({"error": "username parameter is required"}, status=status.HTTP_400_BAD_REQUEST)

    user = get_object_or_404(NewUser, username=user_name)  # ✅ Utilise get_object_or_404 pour gérer les erreurs

    serializer = UserSerializer(user)  # ✅ Pas de many=True ici, c’est un seul utilisateur
    return Response(serializer.data)


@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_user(request):
    user = request.user
    data = request.data

    user.nom = data.get('nom', user.nom)
    user.prenom = data.get('prenom', user.prenom)
    user.username = data.get('username', user.username)
    user.email = data.get('email', user.email)
    user.address = data.get('address', user.address)
    user.post = data.get('post', user.post)

    if 'image' in request.FILES:
        user.image = request.FILES['image']

    user.save()
    serializer = UserSerializer(user, many=False)
    return Response(serializer.data)




# @api_view(['POST'])
# def forgot_password(request):
#    data = request.data

#    user = get_object_or_404(NewUser,email=data['email'])

#    token = get_random_string(40)
#    expire_date = datetime.now() + timedelta(minutes=1)

#    user.profile.reset_password_token = token
#    user.profile.reset_password_expire = expire_date
#    user.profile.save()
#    host = get_current_host(request)

#    link = "{host}auth/reset_password/{token}".format(host=host,token=token)
#    body = "Youre password reset link is :{link}".format(link=link)

#    send_mail(
#        "Password reset for AUB",
#        body,
#        "AUB@aub.mr",
#        [data['email']]
#    )

#    return Response({'message':'Password reset email send to :{email}'.format(email=data['email'])})


@api_view(['POST'])
# @permission_classes([AllowAny])
def forgot_password(request):
    data = request.data

    user = get_object_or_404(NewUser, email=data['email'])

    token = get_random_string(40)
    expire_date = datetime.now() + timedelta(minutes=5)

    user.profile.reset_password_token = token
    user.profile.reset_password_expire = expire_date
    user.profile.save()

    # Use the Angular application's domain here
    frontend_host = "http://10.99.1.2:5173"  # Replace with your Angular app's domain
    link = f"{frontend_host}/reset-password/{token}"

    body = f"Le lien de réinitialisation de votre mot de passe est : {link}"

    send_mail(
        "Réinitialisation de mot de passe pour Workflow de Crédit",
        body,
        "aubnet@aub.mr",
        [data['email']]
    )

    return Response({'message': f'Password reset email sent to: {data["email"]}'})



from django.utils.timezone import now


@api_view(['POST'])
def reset_password(request, token):
    data = request.data

    user = get_object_or_404(NewUser.objects.using('sqlite'), profile__reset_password_token=token)

    # Vérifie si le token est expiré
    if user.profile.reset_password_expire.replace(tzinfo=None) < now().replace(tzinfo=None):
        return Response({'error': 'The token has expired.'}, status=status.HTTP_400_BAD_REQUEST)

    # Vérifie si les mots de passe sont identiques
    if data.get('password') != data.get('confirmPassword'):
        return Response({'error': 'Passwords do not match.'}, status=status.HTTP_400_BAD_REQUEST)

    # Mise à jour du mot de passe
    user.password = make_password(data['password'])
    user.profile.reset_password_token = ""
    user.profile.reset_password_expire = None

    # Sauvegarde dans la base 'sqlite'
    user.save(using='sqlite')
    user.profile.save(using='sqlite')

    return Response({'details': 'Password reset successfully.'}, status=status.HTTP_200_OK)





# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from .models import Credit, ValidationCredit
# from account.models import NewUser, POSTE_POINTS

# class RemonterCreditAPIView(APIView):
#     def post(self, request, credit_id):
#         user_id = request.data.get('user_id')

#         if not user_id:
#             return Response({"error": "user_id est requis."}, status=400)

#         try:
#             user = NewUser.objects.using('sqlite').get(id=user_id)
#         except NewUser.DoesNotExist:
#             return Response({"error": "Utilisateur introuvable."}, status=404)

#         try:
#             credit = Credit.objects.using('sqlite').get(id=credit_id)
#         except Credit.DoesNotExist:
#             return Response({"error": "Crédit introuvable."}, status=404)

#         # Vérifie si cet utilisateur a déjà validé ce crédit
#         if ValidationCredit.objects.using('sqlite').filter(credit=credit, validateur=user).exists():
#             return Response({"error": "Vous avez déjà validé ce crédit."}, status=400)

#         poste = user.post
#         points = POSTE_POINTS.get(poste, 0)

#         # Ajoute la validation
#         ValidationCredit.objects.using('sqlite').create(
#             credit=credit,
#             validateur=user,
#             points=points,
#             poste=poste
#         )

#         # Met à jour les points cumulés
#         credit.points_valides += points
#         if credit.points_valides >= 20:
#             credit.status = 'VALIDÉ'
#         credit.save(using='sqlite')

#         return Response({
#             "message": "Crédit validé et remonté.",
#             "points_cumulés": credit.points_valides,
#             "statut": credit.status
#         }, status=200)