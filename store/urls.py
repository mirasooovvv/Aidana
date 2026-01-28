from django.urls import path
from .views import product_list
from . import views


urlpatterns = [
    path('', product_list, name='product_list'),
    path('about/', views.about, name='about'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('cart/', views.view_cart, name='cart'),
    path('cart/add/<int:product_id>/', views.add_to_cart, name='cart_add'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='cart_remove'),
    path('cart/increase/<int:product_id>/', views.increase_quantity, name='cart_increase'),
    path('cart/decrease/<int:product_id>/', views.decrease_quantity, name='cart_decrease'),
]