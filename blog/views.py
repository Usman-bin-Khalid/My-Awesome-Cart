from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def index(request):
  return render(request, 'blog/index.html')

def about(request):
  return HttpResponse("We are at about")

def contact(request):
  return HttpResponse("We are here to contact us")

def tracker(request):
  return HttpResponse("Track your product")

def search(request):
  return HttpResponse("Search from here")

def productview(request):
  return HttpResponse("Check your product View")

def checkout(request):
  return HttpResponse('Checkout your status')