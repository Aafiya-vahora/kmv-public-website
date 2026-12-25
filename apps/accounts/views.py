from django.http import HttpResponse


def index(request):
    return HttpResponse('Customer accounts: coming in later weeks')
