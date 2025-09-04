from django.urls import path
from .views import *
urlpatterns = [

    #### ------ credit ---------
    # get clients 
    path('comptes-particulier/', CompteClientView.as_view(), name='compte-list'),
    path('comptes-entreprise/', CompteProfessionnelView.as_view(), name='compte-list'),

    #### ------ create demande ---------  # creation credit 
    path('createdemande/', CreateDemandeAPIView.as_view(), name='create-demande'),

    # update credit 
    path('credits/<int:credit_id>/update/', UpdateDemandeAPIView.as_view(), name='update-demande'),
    path('credits/', CreditListAPIView.as_view(), name='credit-list'),
    path('credits/<int:credit_id>/', CreditDetailAPIView.as_view(), name='credit-detail'),


    # delete document
    path('documents/<int:pk>/delete/', DocumentDeleteAPIView.as_view(), name='document-delete'),
    #----- type docuemnt 

     path('types-documents/', TypeUploadFileListAPIView.as_view(), name='types-documents'),


    path('credits/<int:credit_id>/historiques-complet/', CreditHistoriqueCompletAPIView.as_view(), name='credit-historique-complet'),
    #### ------ remonter credit ---------
    path('credits/<int:credit_id>/remonter/', RemonterCreditAPIView.as_view(), name='remonter-credit'),
    #### ------ remonter credit ---------
    path('credits/<int:credit_id>/rejeter/', RejeterCreditAPIView.as_view(), name='rejeter-credit'),
    

    #notification
    
    path('notifications/', UserNotificationListView.as_view(), name='user-notifications'),
    path('notifications/<int:pk>/', NotificationDetailView.as_view(), name='notification-detail'),
    path('notifications/mark-all-as-read/', MarkAllNotificationsAsRead.as_view(), name='mark-all-notifications-read'),

    
    # path("stats-par-agence/", CreditStatsViewParAgence.as_view(), name="credit-stats"),
    path("stats/", CreditStatsView.as_view(), name="credit-stats"),
    path("stats/validateurs-premiers/", ValidationEfficiencyAPIView.as_view(), name="validateurs-premiers"),

    
    path('ncg-lib/', NcgLibView.as_view(), name='ncg-lib'),

]