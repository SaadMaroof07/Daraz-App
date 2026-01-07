from django.db import models
from app import choices
from django.contrib.auth.models import AbstractUser

# Create your models here.
class CustomUser(AbstractUser):
    role=models.CharField(max_length=2,choices=choices.UserRole.choices,default='C')
    phone_number=models.CharField(max_length=50,blank=True,null=True)
    Address=models.CharField(max_length=50,blank=True,null=True)

    def __str__(self):
        return self.username
    


class Category(models.Model):
    shopkeeper=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)


class Item(models.Model):
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    product_name=models.CharField(max_length=100)
    quantity=models.IntegerField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    description=models.CharField(max_length=100)


class Cart(models.Model):
    customer=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    item=models.ForeignKey(Item,on_delete=models.CASCADE)
    quantity=models.IntegerField()

    class Meta:
        unique_together = ('customer', 'item')


class Order(models.Model):
    customer=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    payment=models.CharField(max_length=100,default='pending')
    status=models.CharField(max_length=5,choices=choices.StatusRole.choices,default='P')    


class OrderItem(models.Model):
    order=models.ForeignKey(Order,on_delete=models.CASCADE)
    item=models.ForeignKey(Item,on_delete=models.CASCADE)
    quantity=models.IntegerField()






          





