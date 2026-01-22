from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.sender),
    path('', include('products.urls')), # Главная страница со списком товаров
]