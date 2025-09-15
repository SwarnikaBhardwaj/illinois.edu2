from django.http import HttpResponse


def home(request):
    return HttpResponse("Hello from the students app!")


from django.shortcuts import render

# Create your views here.
