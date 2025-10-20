from django.contrib import admin
from .models import Pays, Competition, Niveau, Epreuve, Athlete

# Register your models here.
class PaysAdmin(admin.ModelAdmin):
    list_display = ('titre', 'hymne')
    
class CompetitionAdmin(admin.ModelAdmin):
    list_display = ('nom_competition',)

class NiveauAdmin(admin.ModelAdmin):
    list_display = ('libelle_niveau', 'competition')

class EpreuveAdmin(admin.ModelAdmin):
    list_display = ('date', 'heure_debut', 'niveau')

class AthleteAdmin(admin.ModelAdmin):
    list_display = ('nom_athlete', 'prenom_athlete', 'date_naissance', 'sexe', 'pays')
    filter_horizontal = ('competition', 'epreuve')
    
admin.site.register(Pays, PaysAdmin)
admin.site.register(Competition, CompetitionAdmin)
admin.site.register(Niveau, NiveauAdmin)
admin.site.register(Epreuve, EpreuveAdmin)
admin.site.register(Athlete, AthleteAdmin)
