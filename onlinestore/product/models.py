from django.db import models


# Create your models here.
class Category(models.Model):
    name = models.CharField(
        max_length=100, unique=True, help_text="enter the category name"
    )
    description = models.TextField(
        null=True, help_text="enter the description of the category"
    )

    def __str__(self):
        return self.name


class Products(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    stock = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    createdAt = models.DateTimeField(auto_now_add=True)
    website = models.URLField(null=True, help_text="https//:www.microsoft.com")
    email = models.EmailField(null=True, help_text="oracle@mysql.co.in")

    def __str__(self):
        return self.name

    # instance method
    def save(self):
        self.name = "moonstone " + self.name
        # self.price = int(self.price) - int(self.price) * 0.10
        super().save()

    def discount_price(self):
        return int(self.price) - int(self.price) * 0.10

    # class method example
    @classmethod
    def count(cls):
        return len(cls.objects.all().values())

    # finding average price using class method
    @classmethod
    def average_price(cls):
        products = cls.objects.all().values()
        total = sum([float(product["price"]) for product in products])
        return total / len(products) if products else 0

    # class meta possibilities
    class Meta:
        ordering = ["-createdAt"]
        verbose_name = "Product"
        verbose_name_plural = "Products"


class ProductImage(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="product_images/")
    alt_text = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"Image for {self.product.name}"


class Orders(models.Model):
    product = models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    order_date = models.DateTimeField(auto_now_add=True)
    shipped = models.BooleanField(default=False)

    def __str__(self):
        return f"Order of {self.quantity} x {self.product.name}"
