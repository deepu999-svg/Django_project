from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    #return HttpResponse("this is practice run with git commits")
    return render(request ,'core/index.html')
    
def about(request):
    return HttpResponse("this is my about view")