
from django.urls import path

from . import views 

urlpatterns = [
    path("", views.index,  name = "ShopHome"),
    path("about/" , views.about, name ="about"),
    path("contact/" , views.contact , name = "contact"),
    path('tracker/' , views.tracker , name='tracker'),
    path('checkout/' , views.checkout, name = 'checkout'),
    path('prodView/<int:myid>' , views.prodView , name = "prodView")

]