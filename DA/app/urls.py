from django.urls import path,include
from rest_framework.routers import DefaultRouter
from app import views

router=DefaultRouter()
router.register('signup',views.SignUp_ViewSet)
router.register('category',views.Category_ViewSet)
router.register('item',views.Item_ViewSet)
router.register('cart',views.Cart_ViewSet)
router.register('order',views.Order_ViewSet)
router.register('orderitem',views.OrderItem_ViewSet)



urlpatterns = [
    path('',include(router.urls)),
    ]