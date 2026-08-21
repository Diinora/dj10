from django.db import models

class Exercise(models.Model):
    ati = models.CharField(max_length=100)
    magliwmat = models.TextField(blank=True)
    qiyinliq_darejasi = models.CharField(max_length=50, default="O'rta")
    kaloriya = models.IntegerField(null=True, blank=True)
    ommabop = models.BooleanField(default=False)



class Trener(models.Model):
    ati = models.CharField(max_length=100)
    qaniygeligi = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    staj = models.IntegerField()
    reyting = models.DecimalField(max_digits=3, decimal_places=1, default=5.0)


class Agza(models.Model):
    ati = models.CharField(max_length=100)
    telefon = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    jagdayi = models.TextField(blank=True)
    maqseti = models.CharField(max_length=150, blank=True)


class Abonement(models.Model):
    agza = models.ForeignKey(Agza, on_delete=models.CASCADE)
    turi = models.CharField(max_length=100, default="Oylik")
    summa = models.DecimalField(max_digits=10, decimal_places=2)
    sane = models.DateField()
    trener_mn = models.BooleanField(default=False)


class Keste(models.Model):
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE)
    trener = models.ForeignKey(Trener, on_delete=models.SET_NULL, null=True)
    kun = models.CharField(max_length=50)
    waqti = models.TimeField()
    izoh = models.TextField(blank=True)

    