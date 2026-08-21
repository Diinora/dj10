from django.urls import path
from .views import index,exercise,trener,abonement,keste
urlpatterns=[
    path('index',index),
    path('exersice',exercise),
    path('trener',trener),
    path('abonement',abonement),
    path('keste',keste)
]