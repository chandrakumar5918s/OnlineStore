from django import forms
from product.models import Category, Products, Orders


class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = [
            "name",
            "description",
            "price",
            "category",
            "stock",
            "is_active",
            "website",
            "email",
        ]


# creating form for the orders
class OrderForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = ["product", "quantity"]
