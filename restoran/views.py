from django.http import HttpResponse
def index(request):
    return HttpResponse(f"welcome!")

def menyu(request):
    return HttpResponse(f"Menyuda .... turli tagam bar")
def tagam(request):
    return HttpResponse(f"tagam turleri:...")

def buyirtpa(request):
    return HttpResponse(f"buyirtpaniz qabil qilindi")

def jumis(request):
    return HttpResponse(f"restoranda jums waqti:....")