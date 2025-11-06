from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # Page d'accueil
    path('produit/<int:product_id>/', views.produit_detail, name='produit_detail'),
    path('categorie/<int:category_id>/', views.category_detail, name='category_detail'),
    path('panier/', views.panier, name='panier'),
    path('ajouter-au-panier/<int:product_id>/', views.ajouter_au_panier, name='ajouter_au_panier'),
    path('retirer-du-panier/<int:item_id>/', views.retirer_du_panier, name='retirer_du_panier'),
]
