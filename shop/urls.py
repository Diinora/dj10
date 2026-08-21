from django.urls import path
from .views import index,onim,magliwmat,skidka,dostavka

urlpatterns=[
    path('index',index),
    path('onim',onim),
    path('magliwmat',magliwmat),
    path('skidka',skidka),
    path('dostavka',dostavka)
]