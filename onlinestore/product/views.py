from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from product.models import Category, Products
import json

# Create your views here.


# a function which creates category
@csrf_exempt
def create_cat(request):
    if request.method == "POST":
        data = json.loads(request.body)
        print("received data ", data)
        print("category name given by user is ", data.get("name"))
        print("category description given by user is ", data.get("description"))
        category = Category.objects.create(
            name=data.get("name"),
            description=data.get("description"),
        )
        return JsonResponse(
            {"message": "Category created successfully", "category_id": category.id}
        )


# a function the helps us create product
@csrf_exempt
def create_product(request):
    if request.method == "POST":  # POST method for creating new data
        data = json.loads(request.body)
        name = data.get("name")
        description = data.get("description")
        price = data.get("price")
        category_id = data.get("category_id")
        stock = data.get("stock")

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return JsonResponse({"error": "Category does not exist"}, status=400)

        product = Products.objects.create(
            name=name,
            description=description,
            price=price,
            category=category,
            stock=stock,
        )
        return JsonResponse(
            {
                "message": "Product created successfully",
                "product_id": product.id,
            },
            status=201,
        )
    return JsonResponse({"error": "Invalid HTTP method"}, status=405)


# creating a function to display all the products
def product_list(request):
    products = Products.objects.all()  # retriveing all the products as queryset
    product_data = []
    for product in products:
        product_data.append(
            {
                "id": product.id,
                "name": product.name,
                "description": product.description,
                "price": str(product.price),
                "category": product.category.name,
                "stock": product.stock,
                "is_active": product.is_active,
                "createdAt": product.createdAt.isoformat(),
                "website": product.website,
                "email": product.email,
            }
        )
    return JsonResponse({"products": product_data})


# updating product table record function
@csrf_exempt
def update_product(request, product_id):
    if request.method == "PUT":  # updation request mode
        data = json.loads(request.body)
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return JsonResponse({"error": "Product does not exist"}, status=404)

        product.name = data.get("name", product.name)
        product.description = data.get("description", product.description)
        product.price = data.get("price", product.price)
        product.stock = data.get("stock", product.stock)
        product.is_active = data.get("is_active", product.is_active)
        product.website = data.get("website", product.website)
        product.email = data.get("email", product.email)
        product.save()

        return JsonResponse({"message": "Product updated successfully"})
    return JsonResponse({"error": "Invalid HTTP method"}, status=405)


# a delete function to delete records from the product table
@csrf_exempt
def delete_product(request, product_id):
    if request.method == "DELETE":  # deletion request mode
        try:
            product = Products.objects.get(id=product_id)
        except Products.DoesNotExist:
            return JsonResponse({"error": "Product does not exist"}, status=404)

        product.delete()
        return JsonResponse({"message": "Product deleted successfully"}, status=204)
    return JsonResponse({"error": "Invalid HTTP method"}, status=405)


from product.forms import ProductForm, OrderForm


# creating a python function which displays product form to receive input
def add_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product-details")
    else:
        form = ProductForm()
    return render(request, "add_product.html", {"form": form})


def add_order(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("product-details")
    else:
        form = OrderForm()
    return render(request, "add_order.html", {"form": form})
