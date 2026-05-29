from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.views.generic import ListView, UpdateView, DeleteView, DetailView
from .models import Voiture, Reservation, Paiement
from .forms import InscriptionForm
from datetime import date, datetime



# Create your views here.
class accueil(ListView):
    model = Voiture
    template_name = 'location/accueil.html'
    context_object_name = 'voitures'
    paginate_by = 2



def inscription(request):
    if request.method == 'POST':
        form = InscriptionForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = False
            user.save()
            login(request, user)
            return redirect('/')
    else:
        form = InscriptionForm()

    return render(request, 'location/inscription.html', {'form': form})


def creer_location(request, id_voiture):
    if not request.user.is_authenticated:
        return redirect('login')

    voiture = get_object_or_404(Voiture, id_voiture=id_voiture)
    utilisateur = request.user

    if request.method == 'POST':
        date_debut = request.POST.get('dateDebut')
        date_fin = request.POST.get('dateFin')

        # Validation des dates
        if not date_debut or not date_fin:
            return render(request, 'location/reservation.html', {
                'voiture': voiture,
                'utilisateur_nom': utilisateur.username,
                'utilisateur_email': utilisateur.email,
                'today': date.today(),
                'erreur': 'Veuillez renseigner les deux dates.'
            })
        
        date_debut = datetime.strptime(date_debut, '%Y-%m-%d').date()
        date_fin = datetime.strptime(date_fin, '%Y-%m-%d').date() 

        if date_fin < date_debut or date_debut < date.today():
            return render(request, 'location/reservation.html', {
                'voiture': voiture,
                'utilisateur_nom': utilisateur.username,
                'utilisateur_email': utilisateur.email,
                'today': date.today(),
                'erreur': 'La date de fin doit être après la date de début ou supérieur à ajourdhui'
            })

        # Création de la réservation
        request.session['reservation_en_cours'] = {
            'id_voiture': id_voiture,
            'dateDebut': date_debut.strftime('%Y-%m-%d'),  # date → string
            'dateFin': date_fin.strftime('%Y-%m-%d'),  
            'voiture_marque': voiture.marque,
            'voiture_modele': voiture.modele,
            'voiture_prix': float(voiture.prix),
        }

        return redirect('creer_paiement')

    return render(request, 'location/reservation.html', {
        'voiture': voiture,
        'utilisateur_nom': utilisateur.username,
        'utilisateur_email': utilisateur.email,
        'today': date.today(),
    })


def creer_paiement(request):
    if not request.user.is_authenticated:
        return redirect('login')

    reservation_data = request.session.get('reservation_en_cours')
    if not reservation_data:
        return redirect('')

    date_debut = datetime.strptime(reservation_data['dateDebut'], '%Y-%m-%d').date()
    date_fin = datetime.strptime(reservation_data['dateFin'], '%Y-%m-%d').date()
    nb_jours = max(1, (date_fin - date_debut).days)
    montant = nb_jours * reservation_data['voiture_prix']

    if request.method == 'POST':
        methode = request.POST.get('methode')

        if not methode:
            return render(request, 'location/paiement.html', {
                'reservation_data': reservation_data,
                'montant': montant,
                'nb_jours': nb_jours,
                'erreur': 'Veuillez choisir une méthode de paiement.'
            })

        voiture = get_object_or_404(Voiture, id_voiture=reservation_data['id_voiture'])

        # Sauvegarde réservation
        reservation = Reservation.objects.create(
            dateDebut=date_debut,
            dateFin=date_fin,
            statut='confirmee',
            utilisateur=request.user,
            voiture=voiture,
            voiture_marque=reservation_data['voiture_marque'],
            voiture_modele=reservation_data['voiture_modele'],
            voiture_prix=reservation_data['voiture_prix'],
        )

        # Sauvegarde paiement
        Paiement.objects.create(
            montant=montant,
            datePaiement=date.today(),
            methode=methode,
            reservation=reservation,
        )

        # Voiture passe en location
        voiture.statut = 'en_location'
        voiture.save()

        # Vider la session
        del request.session['reservation_en_cours']

        return redirect('/')

    return render(request, 'location/paiement.html', {
        'reservation_data': reservation_data,
        'montant': montant,
        'nb_jours': nb_jours,
    })