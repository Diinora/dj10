from django.db import models

class Kategoriya(models.Model):
    ati = models.CharField(max_length=100)
    magliwma = models.TextField(blank=True)
    aktiv = models.BooleanField(default=True)
    tartip_nomer = models.IntegerField(default=0)
    sani = models.IntegerField(default=0)
    

class Mahsulot(models.Model):
    ati = models.CharField(max_length=150)
    kategoriya = models.ForeignKey(Kategoriya, on_delete=models.CASCADE)
    summa = models.DecimalField(max_digits=10, decimal_places=2)
    sani = models.IntegerField(default=0)
    skidka = models.IntegerField(default=0)
    country = models.CharField(max_length=100, blank=True)
    
class Mijoz(models.Model):
    ati = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    manzil = models.CharField(max_length=200, blank=True)
    bonus_ballari = models.IntegerField(default=0)
   
class Buyurtpa(models.Model):
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE)
    sane = models.DateTimeField(auto_now_add=True)
    summa = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    jagdayi = models.CharField(max_length=50, default="Qabil qilindi")
    yetkazib_berish_manzili = models.CharField(max_length=200, blank=True)
    

class Sharh(models.Model):
    mahsulot = models.ForeignKey(Mahsulot, on_delete=models.CASCADE)
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE)
    baha = models.IntegerField(default=5)
    izoh = models.TextField(blank=True)
    sane= models.DateTimeField(auto_now_add=True)
   