from django.db import models
from django.contrib.auth import get_user_model



class Voiture(models.Model):
    STATUT_CHOICES = [
        ('disponible', 'Disponible'),
        ('en_location', 'En location'),
        ('indisponible', 'Indisponible'),
    ]

    id_voiture = models.AutoField(primary_key=True)
    marque = models.CharField(max_length=100)
    modele = models.CharField(max_length=100)
    prix = models.FloatField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='disponible')
    image = models.ImageField(upload_to='voitures/', blank=True, null=True)

    def __str__(self):
        return f"{self.marque} {self.modele}"

    class Meta:
        db_table = 'voiture'

User = get_user_model() #récupère le modèle de l'utilisateur connecté

class Reservation(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('confirmee', 'Confirmée'),
        ('annulee', 'Annulée'),
        ('terminee', 'Terminée'),
    ]

    id_reservation = models.AutoField(primary_key=True)
    dateDebut = models.DateField()
    dateFin = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')

    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reservations')
    voiture = models.ForeignKey(Voiture, on_delete=models.SET_NULL, null=True, blank=True, related_name='reservations')
    
    voiture_marque = models.CharField(max_length=100)
    voiture_modele = models.CharField(max_length=100)
    voiture_prix = models.FloatField()

    def __str__(self):
        return f"Réservation #{self.id_reservation} - {self.utilisateur.username}"

    class Meta:
        db_table = 'reservation'


class Paiement(models.Model):
    METHODE_CHOICES = [
        ('carte', 'Carte bancaire'),
        ('especes', 'Espèces'),
        ('mobile_money', 'Mobile Money'),
        ('virement', 'Virement'),
    ]

    id_paiement = models.AutoField(primary_key=True)
    montant = models.FloatField()
    datePaiement = models.DateField()
    methode = models.CharField(max_length=20, choices=METHODE_CHOICES)
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE, related_name='paiement')

    def __str__(self):
        return f"Paiement #{self.id_paiement} - {self.montant} FCFA"

    class Meta:
        db_table = 'paiement'
