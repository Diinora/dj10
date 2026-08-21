from django.db import models

class Kategoriya(models.Model):
    ati = models.CharField(max_length=100)
    magliwmat = models.TextField(blank=True)
    tartip_nomer = models.IntegerField(default=0)
    taomlar_soni = models.IntegerField(default=0)
    
    

class Taom(models.Model):
    ati = models.CharField(max_length=150)
    kategoriya = models.ForeignKey(Kategoriya, on_delete=models.CASCADE)
    summa = models.DecimalField(max_digits=10, decimal_places=2)
    vegetarian = models.BooleanField(default=False)
    kaloriya = models.IntegerField(null=True, blank=True)
    

class Stol(models.Model):
    raqami = models.IntegerField()
    kolemi = models.IntegerField(default=4)
    bos = models.BooleanField(default=True)
    joylashuvi = models.CharField(max_length=100, blank=True)
    vip = models.BooleanField(default=False)
    etaj = models.IntegerField(default=1)

    

class Mijoz(models.Model):
    ati = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    doimiy_mijoz = models.BooleanField(default=False)
    bonus_ballari = models.IntegerField(default=0)
    
    sevimli_taom = models.ForeignKey(Taom, on_delete=models.SET_NULL, null=True, blank=True)
   

class Buyurtpa(models.Model):
    mijoz = models.ForeignKey(Mijoz, on_delete=models.CASCADE)
    stol = models.ForeignKey(Stol, on_delete=models.SET_NULL, null=True)
    sana = models.DateTimeField(auto_now_add=True)
    
    olib_ketiw = models.BooleanField(default=False)
    ofitsiant = models.CharField(max_length=100, blank=True)
    