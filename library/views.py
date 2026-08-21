from django.http import HttpResponse
def index(request):
    return HttpResponse(f"Welcome!")

def books(request):
    return HttpResponse(f"Bizde ..... dana kitap bar")

def avtor(request):
    return HttpResponse(f"Bizde .... jaziwshinin kitabi bar")

def baylanis(request):
    return HttpResponse(f"baylanis ushin ....")

def jumis(request):
    return HttpResponse(f"jumis waqti ...")
