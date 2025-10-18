from django.shortcuts import render
from django.http import HttpResponse

def pg(request):
    return HttpResponse("this is a sample page")
def about(request):
    return render(request,'index.html')



# Create your views here.
