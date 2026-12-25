from django.http import HttpResponse


def index(request):
    return HttpResponse('Enquiries: coming in later weeks')
