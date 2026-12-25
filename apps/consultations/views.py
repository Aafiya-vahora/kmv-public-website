from django.http import HttpResponse


def index(request):
    return HttpResponse('Consultations: coming in later weeks')
