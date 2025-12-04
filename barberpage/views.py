from django.shortcuts import render

def index(request):
    return render(request, 'landing.html')


def about(request):
    return render(request, 'about.html')

def login(request):
    return render(request, 'login.html')

def customerhome(request):
    return render(request, 'customerhome.html')
