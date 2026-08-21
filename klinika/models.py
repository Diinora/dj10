from django.db import models

class Bolim(models.Model):
    ati=models.CharField(max_length=100)
    etaj=models.IntegerField()
    magliwmat=models.TextField(blank=True)
    aktiv=models.BooleanField(default=True)

class Shipaker(models.Model):
    ati=models.CharField(max_length=100)
    qaniygeligi=models.CharField(max_length=100)
    bolim=models.ForeignKey(Bolim, on_delete=models.CASCADE)
    telefon=models.CharField(max_length=20)
    email=models.EmailField(blank=True)
    staj=models.IntegerField()
    
class Bemor(models.Model):
    ati=models.CharField(max_length=100)
    telefon=models.CharField(max_length=20)
    passport=models.CharField(max_length=20)
    birthday=models.DateField(null=True, blank=True)
    manzil=models.CharField(max_length=200, blank=True)
    
class Qabil(models.Model):
    bemor=models.ForeignKey(Bemor, on_delete=models.CASCADE)
    shipaker=models.ForeignKey(Shipaker, on_delete=models.CASCADE)
    sane=models.DateTimeField()
    shikayat=models.TextField(blank=True)
    tashxis=models.CharField(max_length=200, blank=True)
    
class Dari(models.Model):
    ati=models.CharField(max_length=150)
    magliwmat=models.TextField(blank=True)
    summa= models.DecimalField(max_digits=10, decimal_places=2)
    sani=models.IntegerField(default=0)
    retsept_kerak=models.BooleanField(default=True)
