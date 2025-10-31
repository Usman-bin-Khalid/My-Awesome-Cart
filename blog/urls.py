
from django.urls import path

from . import views 

urlpatterns = [
    path("", views.index,  name = "BlogHome"),
    path('about/' , views.about, name="About Us"),
    path('contact/' , views.contact, name='contact'),
    path('tracker' , views.tracker, name='TrackingStatus'),
    path('search/' , views.search, name='Search'),
    path('productView/' , views.productview, name='ProductView'),
    path('checkout/' , views.checkout, name='CheckOut')




    
]