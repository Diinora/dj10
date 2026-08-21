from django.urls import path
from .views import index,shipaker,magliwmat,registraciya,tez_jardem
urlpatterns=[
    path('index',index),
    path('shipaker',shipaker),
    path('magliwmat',magliwmat),
    path('inderegistraciyax',registraciya),
    path('tez_jardem',tez_jardem)
]