from django.urls import path
from . import views
from .views import accueil
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', accueil.as_view(), name="accueil"),
    path('inscription/', views.inscription, name="inscription"),
    path('login/', auth_views.LoginView.as_view(template_name='location/connexion.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('location/<int:id_voiture>/', views.creer_location, name='creer_location'),
    path('paiement/<int:id_reservation>/', views.creer_paiement, name='creer_paiement'),
    path('paiement/', views.creer_paiement, name='creer_paiement'),
]
