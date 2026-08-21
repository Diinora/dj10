from django.urls import path
from .views import index,menyu,tagam,buyirtpa,jumis

urlpatterns=[
    path('index',index),
    path('menyu',menyu),
    path('tagam',tagam),
    path('buyirtpa',buyirtpa),
    path('jumis',jumis)
]