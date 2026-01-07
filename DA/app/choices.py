from django.db import models

class UserRole(models.TextChoices):
    SUPERADMIN='SA','Super Admin'
    SHOPKEEPER='SK','Shop Keeper'
    CUSTOMER='C','Customer'


class StatusRole(models.TextChoices):
    PENDING='P','Pending'
    SHIPPED='S','Shipped'
    DELIVERED='D','Delivered'
    CANCELLED='C','Cancelled'    