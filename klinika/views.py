from django.http import HttpResponse

def index(request):
    return HttpResponse(f"Klinikamizga xosh kelipsiz!")

def shipaker(request):
    return HttpResponse(f"Klinikada ... shipakerler xizmet korsetpekte")

def magliwmat(request):    
    return HttpResponse(f"shipakerler haqqinda magliwmat")

def registraciya(request):
    return HttpResponse(f"qabillaw waqti:")

def tez_jardem(request):
    return HttpResponse(f"tez jardem bolimi:")