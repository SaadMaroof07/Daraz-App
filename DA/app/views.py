from django.shortcuts import render
from rest_framework import viewsets,filters
from app import models
from app import serializers
from app import permission
from rest_framework.response import Response
from rest_framework.decorators import action, permission_classes
from rest_framework.exceptions import PermissionDenied
from django_filters.rest_framework import DjangoFilterBackend
from app.filters import ItemFilter
from django.db import transaction


# Create your views here.

class SignUp_ViewSet(viewsets.ModelViewSet):
    queryset=models.CustomUser.objects.all()
    serializer_class=serializers.CustomUser_Serializer

    @action(detail=True, methods=['POST'], permission_classes=[permission.ISAdminRole])
    def make_shopkeeper(self, request, pk=None):
        try:
            user = models.CustomUser.objects.get(pk=pk)
        except models.CustomUser.DoesNotExist:
            return Response({"error": "User not found"}, status=404)

        # check karo agar already shopkeeper hai
        if user.role == 'SK':
            return Response({"message": f"{user.username} is already a shopkeeper"})

        # warna uska role update kardo
        user.role = 'SK'
        user.save()

        return Response({"message": f"{user.username} is now a shopkeeper"})


class Category_ViewSet(viewsets.ModelViewSet):
    queryset=models.Category.objects.all()
    serializer_class=serializers.Category_Serializer
    permission_classes=[permission.IsShopKeeper_or_Admin]

    def perform_create(self, serializer):
        # Jab nayi category banti hai to shopkeeper = current logged-in user
        serializer.save(shopkeeper=self.request.user)


class Item_ViewSet(viewsets.ModelViewSet):
    queryset=models.Item.objects.all()
    serializer_class=serializers.Item_Serializer
    permission_classes=[permission.IsShopKeeper_or_Admin]

    
    filter_backends = [DjangoFilterBackend,filters.SearchFilter]
    filterset_class = ItemFilter
    search_fields = ['product_name', 'description']

    def perform_create(self, serializer):
        # user ne jis category me product add karna chaha, wo le lo
        category = serializer.validated_data['category']

        # check karo: kya is category ka shopkeeper current logged-in user hai?
        if category.shopkeeper != self.request.user:
            # agar nahi hai to error do
            raise PermissionDenied("Aap sirf apni category me item add kar sakte hain")

        # sab sahi hai to item save kar do
        serializer.save()


class Cart_ViewSet(viewsets.ModelViewSet):
    queryset=models.Cart.objects.all()
    serializer_class=serializers.Cart_Serializer  
    permission_classes=[permission.IsCustomer] 
    
    def get_queryset(self):
        return models.Cart.objects.filter(customer=self.request.user)
    
    def perform_create(self, serializer):
        customer = self.request.user   # 1. Kaunsa user item add kar raha hai
        item = serializer.validated_data['item']   # 2. Kaunsa product add ho raha hai
        quantity = serializer.validated_data['quantity']  # 3. Kitni quantity add karni hai

    # 4. Pehle check karo: kya ye item is user ke cart me pehle se hai?
        cart_item = models.Cart.objects.filter(customer=customer, item=item).first()

        if cart_item:  # Agar item already cart me hai
            new_quantity = cart_item.quantity + quantity   # purani + nayi quantity

        # 5. Check karo stock se zyada tou nahi
            if new_quantity > item.quantity:
                raise serializers.ValidationError("Stock me itni quantity available nahi hai")

        # 6. Agar stock ke andar hai → update kar do
            cart_item.quantity = new_quantity
            cart_item.save()
        
        else:  # Agar item cart me pehli baar add ho raha hai
            if quantity > item.quantity:   # stock check
                raise serializers.ValidationError("Stock me itni quantity available nahi hai")

        # 7. Agar stock sahi hai → naya row banao
        serializer.save(customer=customer)

    def perform_update(self, serializer):
    # User jis cart item ko update kar raha hai, wo item lo
        item = serializer.validated_data.get('item', serializer.instance.item)

    # User jo new quantity bhej raha hai, wo lo (agar bheji hi hai)
        quantity = serializer.validated_data.get('quantity', serializer.instance.quantity)

    # Check karo: kya user ki new quantity stock se zyada hai?
        if quantity > item.quantity:
            raise serializers.ValidationError("Itni quantity stock me nahi hai")

    # Agar sab theek hai → update save kar do
        serializer.save()

    def perform_destroy(self, instance):
        if instance.customer != self.request.user:
            raise serializers.ValidationError("Aap sirf apne cart ke items delete kar sakte ho")
        instance.delete()    
    

class Order_ViewSet(viewsets.ModelViewSet):
    queryset=models.Order.objects.all()
    serializer_class=serializers.Order_Serializer 


    def get_queryset(self):
        user = self.request.user  # current login user mil gaya

    # agar user ka role customer hai to sirf uske orders dikhao
        if user.role == 'C':
            return models.Order.objects.filter(customer=user)
    
    # agar admin ya shopkeeper hai to sab orders dekh sakta hai
        return models.Order.objects.all()
    
    def perform_create(self, serializer):
        user = self.request.user

        if user.role != 'C':
            raise PermissionDenied("Sirf customers order bana sakte hain.")
        

        cart_items = models.Cart.objects.filter(customer=user)

        if not cart_items.exists():
            raise PermissionDenied("Aapka cart khali hai, order nahi ban sakta.")
        
        with transaction.atomic():

            # 🔹 Step 1: Pehle stock check karo
            for cart_item in cart_items:
                item = cart_item.item
                if item.quantity < cart_item.quantity:
                    raise PermissionDenied(
                        f"'{item.product_name}' ka stock available nahi hai quantity kam karein."
                    )
        
            serializer.save(customer=user , payment='pending', status='processing')

        # Stock update karo
        for cart_item in cart_items:
            item = cart_item.item
            item.quantity -= cart_item.quantity  # stock se minus
            item.save()

        # Cart clear karo
        cart_items.delete()

    def update(self, request, *args, **kwargs):
        user = request.user
        if user.role not in ['SA', 'SK']:  # ya 'A' agar tumne custom admin role rakha
            raise PermissionDenied("Sirf admin ya super admin payment/status update kar sakta hai.")
        return super().update(request, *args, **kwargs)
    
    
class OrderItem_ViewSet(viewsets.ModelViewSet):
    queryset=models.OrderItem.objects.all()
    serializer_class=serializers.OrderItem_Serializer
    permission_classes=[permission.IsShopKeeper_or_Admin]

    def get_queryset(self):
        user = self.request.user

        # Admin ya Shopkeeper → sab items dekh sakte hain
        if user.role in ['SA', 'SK']:
            return models.OrderItem.objects.all()

        # Customer → sirf apne orders ke items dekh sakta hai
        if user.role == 'C':
            return models.OrderItem.objects.filter(order__customer=user)

        # Default empty queryset agar koi aur role hua
        return models.OrderItem.objects.none()
    
    def perform_destroy(self, instance):
    # related item nikal lo
        item = instance.item
    
    # jitni quantity order me thi, utni stock me wapas add kar do
        item.quantity = max(0, item.quantity + instance.quantity)
        item.save()
    
    # ab order item ko delete kar do
        instance.delete()







    


  

     

    
   

   

    
         

 

  