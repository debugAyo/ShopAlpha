from django.urls import path
from . import views

urlpatterns = [
    path('', views.CartView.as_view(), name='cart'),
    path('items/', views.CartItemCreateView.as_view(), name='cart-add'),
    path('items/<int:item_id>/', views.CartItemUpdateView.as_view(), name='cart-item'),
    path('clear/', views.CartClearView.as_view(), name='cart-clear'),
]