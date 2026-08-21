from django.http import HttpResponse
def index(request):
    return HttpResponse(f"Sport zaliga xush kelibsiz!")

def exercise(request):
    return HttpResponse(f"Bizde ... sport turleri bar")

def trener(request):
    return HttpResponse(f"bizde ... trenerler bar")

def abonement(request):
    return HttpResponse(f"ayliq abonement : ... som")

def keste(request):
    return HttpResponse(f"exercise: ")