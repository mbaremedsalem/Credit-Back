from django.core.mail import send_mail

# def send_validation_email(user_email, credit_reference):
#     send_mail(
#         subject='Nouvelle demande de validation',
#         message=f'Vous avez une nouvelle demande de validation du crédit {credit_reference}.',
#         from_email='mahmedou500@gmail.com',
#         recipient_list=[user_email],
#         fail_silently=False,
#     )


def send_validation_email(user_email, credit_client, credit_montant,  credit_reference, validateur):
    subject = f"Demande de validation - Crédit {credit_reference}"
    message = (
        f"Bonjour {validateur.post} ({validateur.prenom} {validateur.nom}),\n\n"
        f"Vous avez une nouvelle demande de validation pour le crédit portant le client: {credit_client} - Montant: {credit_montant} .\n"
        f"Merci de vous connecter à la plateforme pour examiner et traiter cette demande.\n\n"
        f"Cordialement,\n"
    )

    send_mail(
        subject=subject,
        message=message,
        from_email='aubnet@aub.mr',
        recipient_list=[user_email],
        fail_silently=False,
    )
