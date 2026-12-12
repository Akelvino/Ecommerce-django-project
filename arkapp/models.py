from django.db import models
from django.contrib.auth.models import User
from cloudinary.models import CloudinaryField

# Create your models here.
class Custormer(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100, blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    price = models.FloatField()
    digital = models.BooleanField(default=False, null=False, blank=True)
    image = CloudinaryField('image', null=True, blank=True)

    def __str__(self):
        return self.name

    @property
    def imageURL(self):
        try:
            url = self.image.url
        except:
            url =''
        return url

class Order(models.Model):
    custormer = models.ForeignKey(Custormer, on_delete=models.SET_NULL, null=True, blank=True)
    date_order = models.DateTimeField(auto_now_add=True)
    complete = models.BooleanField(default=False)
    transaction_id = models.CharField(max_length=10)

    def __str__(self):
        return str(self.id)

    @property
    def get_cat_total(self):
        ordritems = self.orderitem_set.all()
        total = sum([item.get_total for item in ordritems])
        return total

    @property
    def get_cat_items(self):
        ordritems = self.orderitem_set.all()
        total = sum([item.quantity for item in ordritems])
        return total

class OrderItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
    quantity = models.IntegerField(default=0, null=True, blank=True)
    date_added = models.DateTimeField(auto_now_add=True)

    @property
    def get_total(self):
        total = self.product.price * self.quantity
        return total

class ShippingAddress(models.Model):
     custormer = models.ForeignKey(Custormer, on_delete=models.SET_NULL, null=True, blank=True)
     order = models.ForeignKey(Order, on_delete=models.SET_NULL, null=True)
     address = models.CharField(max_length=100, null=False)
     city = models.CharField(max_length=100, null=False)
     zipcode = models.CharField(max_length=100, null=False)
     date_added = models.DateTimeField(auto_now_add=True)

     def __str__(self):
         return self.address