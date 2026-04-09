from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status

from .models import Cart, CartItem
from .serializers import CartItemSerializer
from products.models import Product


class CartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        cart, created = Cart.objects.get_or_create(user=request.user)
        
        # Self-healing: Purge any lingering 0 or negative quantity items
        cart.items.filter(quantity__lte=0).delete()

        items = cart.items.all()

        serializer = CartItemSerializer(items, many=True)

        return Response({"items": serializer.data})

    def delete(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        cart.items.all().delete()
        return Response({"message": "Cart cleared successfully"})


class AddToCartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        product_id = request.data.get("product_id")
        quantity = request.data.get("quantity", 1)

        try:
            product = Product.objects.get(id=product_id)
        except Product.DoesNotExist:
            return Response(
                {"error": "Product not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        cart, created = Cart.objects.get_or_create(user=request.user)

        item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product
        )

        if not created:
            item.quantity += int(quantity)
        else:
            item.quantity = quantity

        item.save()

        return Response({"message": "Item added to cart successfully"})
    

class CartItemDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, itemId):

        try:
            item = CartItem.objects.get(id=itemId)
        except CartItem.DoesNotExist:
            return Response(
                {"error": "Item not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        quantity = int(request.data.get("quantity", item.quantity))

        if quantity <= 0:
            item.delete()
            return Response({"message": "Cart item removed automatically due to 0 quantity"})

        item.quantity = quantity
        item.save()

        return Response({"message": "Cart item updated successfully"})

    def delete(self, request, itemId):

        try:
            item = CartItem.objects.get(id=itemId)
        except CartItem.DoesNotExist:
            return Response(
                {"error": "Item not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        item.delete()

        return Response({"message": "Cart item removed successfully"})

class CartSummaryAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        cart, created = Cart.objects.get_or_create(user=request.user)

        items = cart.items.all()

        subtotal = 0

        for item in items:
            subtotal += item.product.discounted_price * item.quantity

        discount = 0
        delivery_fee = 50

        total = subtotal + delivery_fee - discount

        return Response({
            "subtotal": subtotal,
            "discount": discount,
            "total": total,
            "deliveryFee": delivery_fee
        })
