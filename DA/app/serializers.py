from rest_framework import serializers
from app import models

class CustomUser_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.CustomUser
        fields=['username', 'password','email', 'role', 'phone_number','Address']

        extra_kwargs={
            'password':{'write_only':True}
        }

        extra_kwargs = {
    'role': {'read_only': True}
}


    def create(self,validate_data):
        password=validate_data.pop('password',None)
        user=self.Meta.model(**validate_data)
        if password:
            user.set_password(password)
            user.save()
            return user

    def update(self, instance, validated_data):
        password=validated_data.pop('password',None)
        for attr,value in validated_data.items():
            setattr(instance,attr,value)
        if password:
            instance.set_password(password)
            instance.save()
            return instance
        

class Category_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Category
        fields=['id', 'name']

        extra_kwargs = {
            'shopkeeper': {'read_only': True}
        }


class Item_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Item
        fields=['id', 'category', 'product_name', 'quantity', 'price','description']      

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError("Quantity must be greater than 0.")
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Price must be greater than 0.")
        return value 


class Cart_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Cart
        fields=['id', 'customer', 'item', 'quantity'] 
        read_only_fields = ['customer']   


class Order_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.Order
        fields=['id', 'customer', 'payment', 'status']
        read_only_fields=['customer']
        

class OrderItem_Serializer(serializers.ModelSerializer):
    class Meta:
        model=models.OrderItem
        fields=['id', 'order', 'item', 'quantity']        


                







