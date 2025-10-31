from django.db import models

# Create your models here.
# Product table ka nam hy jis mai hum data store kryn gy 
# Is ko hum ny models class sy inherit kr lia hy
class Product(models.Model):
  product_Id = models.AutoField
  product_name = models.CharField(max_length=50)
  category = models.CharField(max_length=50, default="")
  price = models.IntegerField(default= 0)
  image = models.ImageField(upload_to="shop/images", default="")
  subCategory = models.CharField(max_length=50, default="")
  desc = models.CharField(max_length=1000)
  pub_date = models.DateField('')


  # If we want instead of default Product exact Product name
  def __str__(self):
    return self.product_name
  
class Contact(models.Model):
  msg_id = models.AutoField(primary_key=True)
  name = models.CharField(max_length=50)
  email = models.CharField(max_length=70)
  phone = models.CharField(max_length=70)
  desc = models.CharField(max_length=500)

  def __str__(self):
    return self.name
  

class Orders(models.Model):
  order_id = models.AutoField(primary_key=True)
  items_json = models.CharField(max_length=5000)  
  name = models.CharField(max_length=200)
  email = models.CharField(max_length=30)
  address = models.CharField(max_length=900)
  city = models.CharField(max_length=500)
  state = models.CharField(max_length=300)
  zip_code = models.CharField(max_length=500)
  phone = models.CharField(max_length=15)

  def __str__(self):
    return self.name


      