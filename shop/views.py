from django.shortcuts import render
from django.http import HttpResponse

from .models import Product, Contact , Orders
from math import ceil
# Create your views here.
from django.shortcuts import render
from math import ceil
from .models import Product
def index(request):
    # Get all unique categories
    categories = Product.objects.values_list('category', flat=True).distinct()
    
    allProds = []
    for cat in categories:
        products = Product.objects.filter(category=cat)
        n = len(products)
        nSlides = n // 4 + ceil((n / 4) - (n // 4))  # 4 per row

        # Add each category’s product list + extra info
        allProds.append([products, range(1, nSlides), nSlides, cat])

    params = {'allProds': allProds}
    return render(request, 'shop/index.html', params)

def about(request):
  return render(request, 'shop/about.html')


def tracker(request):
   return render(request, "shop/tracker.html")

def checkout(request):
    if request.method == "POST":
        items_json = request.POST.get('itemsJson', '')
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        address = request.POST.get('address', '')
        city = request.POST.get('city', '')
        state = request.POST.get('state', '')
        zip_code = request.POST.get('zip_code', '')
        phone = request.POST.get('phone', '')

        order = Orders(
            items_json=items_json,
            name=name,
            email=email,
            address=address,
            city=city,
            state=state,
            zip_code=zip_code,
            phone=phone
        )
        order.save()

        # Optionally pass a success message to template
        return render(request, "shop/checkout.html", {"success": True})

    return render(request, "shop/checkout.html")

# def checkout(request):
#    if request.method == "POST":
#       name = request.POST.get('name', '')
#       print(name)
#       email = request.POST.get('email' , '')
#       print(email)
#       address = request.POST.get('address' , '')
#       city = request.POST.get('city' , '')
#       state = request.POST.get('state' , '')
#       zip_code = request.POST.get('zip_code' , '')
#       phone = request.POST.get('phone' , '')
#       orders = Orders(name = name , email = email , address = address , city = city , state = state,
#                       zip_code = zip_code , phone = phone)
#       orders.save()
#    return render(request , "shop/checkout.html")

def contact(request):
   if request.method == "POST":
      # html waly contact us page mai name add krna pry ga name mai
      name = request.POST.get('name' , '')
      print(name)
      email = request.POST.get('email' , '')
      print(email)
      phone = request.POST.get('phone' , '')
      print(phone)
      desc = request.POST.get('desc' , '')
      print(desc)
      contact = Contact(name = name , email = email, phone = phone, desc = desc)
      contact.save()
      
   return render(request , "shop/contact.html")

def prodView(request , myid):
   # Fetch the Products using Id
   product  = Product.objects.filter(id = myid)
   print(product)
   return render(request , 'shop/prodView.html' , {'product' : product[0]})