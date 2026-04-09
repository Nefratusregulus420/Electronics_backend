from rest_framework import serializers
from .models import CartItem

class CartItemSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(source="product.name")
    price = serializers.DecimalField(
        source="product.discounted_price",
        max_digits=10,
        decimal_places=2
    )
    image = serializers.URLField(source="product.image")

    class Meta:
        model = CartItem
        fields = [
            "id",
            "product",
            "product_name",
            "price",
            "image",
            "quantity",
        ]