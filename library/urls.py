from django.urls import path
from .views import index,books,avtor,baylanis,jumis

urlpatterns=[
    path('menyu',index),
    path('books',books),
    path('avtor',avtor),
    path('baylanis',baylanis),
    path('jumis',jumis)
    
]
