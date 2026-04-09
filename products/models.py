from django.db import models


class Category(models.Model):

    name = models.CharField(max_length=200)

    image = models.URLField()

    def __str__(self):
        return self.name


class Product(models.Model):

    name = models.CharField(max_length=255)

    price = models.DecimalField(max_digits=10, decimal_places=2)

    discounted_price = models.DecimalField(max_digits=10, decimal_places=2)

    discount = models.IntegerField()

    image = models.URLField()

    description = models.TextField()

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    def __str__(self):
        return self.name