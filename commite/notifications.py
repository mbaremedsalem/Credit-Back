from .models import NewUser
from .email import send_validation_email  # on importe la fonction

def notify_next_validateur(credit, validateur_actuel):
    next_point = validateur_actuel.poit + 1

    try:
        # validateurs_suivants = NewUser.objects.filter(poit=next_point, is_active=True)
        validateurs_suivants = NewUser.objects.using('sqlite').filter(poit=next_point, is_active=True)
        print("validateurs : ", validateurs_suivants)
        
        for user in validateurs_suivants:
            print(f"Notifier {user.username} pour le crédit {credit.reference}")
            send_validation_email(user.email, credit.reference)

    except NewUser.DoesNotExist:
        print("Pas de validateur suivant.")
