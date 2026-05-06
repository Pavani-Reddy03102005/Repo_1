from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def hyd(request):
    places=['Charminar','Golconda Fort','Ramoji Film City','Hussain Sagar Lake']
    context={'places': places}
    return render(request,'hyd.html', context)
def charminar(request):
    response="<h1>Welcome to Charminar</h1>"
    return HttpResponse(response)

