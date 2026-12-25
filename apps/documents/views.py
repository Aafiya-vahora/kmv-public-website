from django.http import HttpResponse


def index(request):
    return HttpResponse('Document uploads: coming in later weeks')
