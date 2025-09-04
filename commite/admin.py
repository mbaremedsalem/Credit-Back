from django.contrib import admin
from .models import *
admin.site.site_header = "ADMIN WORKFLLOW CREDIT"
# Register your models here.


class DemandeAdminConfig(admin.ModelAdmin):
    model = Credit
    search_fields = ('client', 'montant','duree','status','motif_rejet','date_demande','reference', 'points_valides')
    list_filter = ('client', 'montant','duree','status','date_demande','motif_rejet','reference', 'points_valides')
    # ordering = ('montant')  # Update the ordering field here
    list_display = ('client', 'montant','duree','status','date_demande','motif_rejet','reference', 'points_valides')
    fieldsets = (
        (None, {'fields': ('client', 'montant','duree','status','motif_rejet','reference', 'points_valides')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('client','montant','duree','status','motif_rejet','date_demande','reference', 'points_valides')
            }
         ),
    )

admin.site.register(Client)
admin.site.register(Credit,DemandeAdminConfig)
admin.site.register(Document)
admin.site.register(ValidationCredit)
admin.site.register(Notification)
admin.site.register(TypeUploadFile)




