from rest_framework import serializers
from .models import Order, OrderItem


class OrderItemSerializer(serializers.ModelSerializer):
    subtotal = serializers.ReadOnlyField()

    class Meta:
        model = OrderItem
        fields = ('id', 'product', 'product_name', 'unit_price', 'quantity', 'subtotal')


class OrderListSerializer(serializers.ModelSerializer):
    item_count = serializers.SerializerMethodField()
    can_cancel = serializers.ReadOnlyField()

    class Meta:
        model = Order
        fields = ('id', 'status', 'total_amount', 'item_count', 'can_cancel', 'created_at')

    def get_item_count(self, obj):
        return obj.items.count()


class OrderDetailSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    can_cancel = serializers.ReadOnlyField()

    class Meta:
        model = Order
        fields = ('id', 'status', 'total_amount', 'shipping_address',
                  'notes', 'items', 'can_cancel', 'created_at', 'updated_at')


class CreateOrderSerializer(serializers.Serializer):
    shipping_address = serializers.CharField()
    notes = serializers.CharField(required=False, allow_blank=True)

    def validate(self, data):
        user = self.context['request'].user
        cart = getattr(user, 'cart', None)
        if not cart or not cart.items.exists():
            raise serializers.ValidationError('Your cart is empty.')
        return data

    def create(self, validated_data):
        from cart.models import Cart
        user = self.context['request'].user
        cart = Cart.objects.get(user=user)

        total = sum(item.product.price * item.quantity for item in cart.items.all())

        order = Order.objects.create(
            user=user,
            total_amount=total,
            shipping_address=validated_data['shipping_address'],
            notes=validated_data.get('notes', ''),
        )

        for cart_item in cart.items.select_related('product'):
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                product_name=cart_item.product.name,
                unit_price=cart_item.product.price,
                quantity=cart_item.quantity,
            )
            # Decrement stock
            cart_item.product.stock -= cart_item.quantity
            cart_item.product.save()

        # Clear cart
        cart.items.all().delete()
        return order