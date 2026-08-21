from django.contrib import admin

from .models import Janr,Avtor,Kitap,Kitapxan,Ijara
admin.site.register(Janr)
admin.site.register(Avtor)
admin.site.register(Kitap)
admin.site.register(Kitapxan)
admin.site.register(Ijara)