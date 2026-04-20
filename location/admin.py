from django.contrib import admin
from .models import Voiture, Reservation, Paiement




# ─────────────────────────────────────────
# VOITURE
# ─────────────────────────────────────────

@admin.register(Voiture)
class VoitureAdmin(admin.ModelAdmin):
    list_display = ('id_voiture', 'marque', 'modele', 'prix', 'statut')
    search_fields = ('marque', 'modele')
    list_filter = ('statut', 'marque')
    ordering = ('marque',)


# ─────────────────────────────────────────
# RESERVATION
# ─────────────────────────────────────────

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('id_reservation', 'utilisateur', 'voiture_marque', 'voiture_modele', 'dateDebut', 'dateFin', 'statut')
    search_fields = ('utilisateur__nom', 'voiture_marque', 'voiture_modele')
    list_filter = ('statut', 'dateDebut')
    ordering = ('-dateDebut',)
    readonly_fields = ('voiture_marque', 'voiture_modele', 'voiture_prix')


# ─────────────────────────────────────────
# PAIEMENT
# ─────────────────────────────────────────

@admin.register(Paiement)
class PaiementAdmin(admin.ModelAdmin):
    list_display = ('id_paiement', 'reservation', 'montant', 'datePaiement', 'methode')
    search_fields = ('reservation__id_reservation', 'methode')
    list_filter = ('methode', 'datePaiement')
    ordering = ('-datePaiement',)

# Register your models here.
