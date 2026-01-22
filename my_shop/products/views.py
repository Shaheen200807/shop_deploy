from django.views.generic import ListView
from .models import Product

class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html' # Мы создадим этот файл сейчас
    context_object_name = 'products'