from django.db import models

class Janr(models.Model):
    ati=models.CharField(max_length=100)
    magliwmat=models.TextField(blank=True)
    kitap_Sani=models.IntegerField(default=0)
    ommabop=models.BooleanField(default=False)
    jas_shegarasi=models.CharField(max_length=50, default="Barcha yosh")
   
class Avtor(models.Model):
    ati=models.CharField(max_length=100)
    mamleket=models.CharField(max_length=100)
    biografiya=models.TextField(blank=True)
    kitap_Sani = models.IntegerField(default=0)
    email = models.EmailField(blank=True)

class Kitap(models.Model):
    ati=models.CharField(max_length=150)
    avtor=models.ForeignKey(Avtor, on_delete=models.CASCADE)
    janr=models.ForeignKey(Janr, on_delete=models.CASCADE)
    nashr_jili=models.IntegerField()
    til = models.CharField(max_length=50, default="O'zbek")
   
class Kitapxan(models.Model):
    ati=models.CharField(max_length=100)
    telefon=models.CharField(max_length=20)
    email=models.EmailField(blank=True)
    aktiv_karta=models.BooleanField(default=True)
    manzil=models.CharField(max_length=200, blank=True)


class Ijara(models.Model):
    kitap=models.ForeignKey(Kitap, on_delete=models.CASCADE)
    kitapxan=models.ForeignKey(Kitapxan, on_delete=models.CASCADE)
    jarima = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    uzaytirilgan = models.BooleanField(default=False)
    izoh = models.TextField(blank=True)

