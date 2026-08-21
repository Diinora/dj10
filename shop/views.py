from django.http import HttpResponse
def index(request):
    return HttpResponse('welcome')
def onim(request):
    return HttpResponse('dukanimizda .... onim bar')

def magliwmat(request):
    return HttpResponse('onim turleri,atlari:...')
def skidka(request):
    return HttpResponse('bugin bizde ... shegirme')

def dostavka(request):
    return HttpResponse('jetkerip beriw 24 saat ishinde amelge asiriladi')