from django.urls import path
from product.views import (
    create_cat,
    create_product,
    product_list,
    update_product,
    delete_product,
    add_product,
    add_order,
)

urlpatterns = [
    path("create-category/", create_cat, name="create_category"),
    path("create-product/", create_product, name="create_product"),
    path("product-list/", product_list, name="product-details"),
    path("update/<int:product_id>/", update_product),
    path("delete/<int:product_id>/", delete_product),
    path("add-product/", add_product, name="add_product"),
    path("add-order/", add_order, name="add_order"),
]
