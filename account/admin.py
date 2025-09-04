from django.contrib import admin
from .models import *
# Register your models here.
admin.site.site_header = "commite credit"

class ChartAdmin(admin.ModelAdmin):
    search_fields = ('name', 'code', 'createedAt')
    list_filter = ('name', 'code', 'createedAt')
    ordering = ('-createedAt',)
    list_display = ('name', 'code', 'createedAt')

class UserAdminConfig(admin.ModelAdmin):
    model = NewUser
    search_fields = ('email','nom', 'phone','prenom','post','image','username', 'agnece')
    list_filter = ('email', 'nom', 'phone','post','poit', 'image','is_active', 'is_staff','username', 'agnece')
    ordering = ('nom',)  # Update the ordering field here
    list_display = ('phone','email', 'nom', 'post','poit','image','prenom','username','role','is_superuser','plafont',
                    'is_active', 'is_staff', 'is_blocked', 'password','agnece')
    fieldsets = (
        (None, {'fields': ('email', 'nom','post','image','prenom','username','phone','role','plafont','poit')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_blocked')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'nom','post','image','prenom','phone','username','plafont','is_active', 'is_staff', 'is_blocked', 'agnece')
            }
         ),
    )

class ValidateurAdminConfig(admin.ModelAdmin):
    model = Validateur
    search_fields = ('email','nom', 'phone','prenom','post','image','username')
    list_filter = ('email', 'nom', 'phone','post','image','is_active', 'is_staff','username')
    ordering = ('nom',)  # Update the ordering field here
    list_display = ('phone','email', 'nom', 'post','image','prenom','username','role','is_superuser','plafont',
                    'is_active', 'is_staff', 'is_blocked', 'password',)
    fieldsets = (
        (None, {'fields': ('email', 'nom','post','image','prenom','username','phone','role','plafont')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_blocked')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'nom','post','image','prenom','phone','username','plafont','is_active', 'is_staff', 'is_blocked')
            }
         ),
    )

class CreateurAdminConfig(admin.ModelAdmin):
    model = Createur
    search_fields = ('email','nom', 'phone','prenom','post','image','username')
    list_filter = ('email', 'nom', 'phone','post','image','is_active', 'is_staff','username')
    ordering = ('nom',)  # Update the ordering field here
    list_display = ('phone','email', 'nom', 'post','image','prenom','username','role','is_superuser','plafont',
                    'is_active', 'is_staff', 'is_blocked', 'password',)
    fieldsets = (
        (None, {'fields': ('email', 'nom','post','image','prenom','username','phone','role','plafont')}),
        ('Permissions', {'fields': ('is_staff', 'is_active', 'is_blocked')}),
    )

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'nom','post','image','prenom','phone','username','plafont','is_active', 'is_staff', 'is_blocked')
            }
         ),
    )

admin.site.register(NewUser,UserAdminConfig)
admin.site.register(Createur,CreateurAdminConfig)
admin.site.register(Validateur,ValidateurAdminConfig)
admin.site.register(Direction, ChartAdmin)
admin.site.register(Profile)
