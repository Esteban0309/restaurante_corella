# store/serializers/order.py
from rest_framework import serializers
from store.models import Order, OrderItem, Product
from store.serializers.product import ProductSummarySerializer


class OrderItemSerializer(serializers.ModelSerializer):
    plato = ProductSummarySerializer(source='product', read_only=True)
    subtotal = serializers.SerializerMethodField()

    class Meta:
        model  = OrderItem
        fields = ['id', 'plato', 'quantity', 'unit_price', 'subtotal']
        read_only_fields = ['id', 'unit_price']

    def get_subtotal(self, obj):
        return obj.subtotal


class OrderSerializer(serializers.ModelSerializer):
    items         = OrderItemSerializer(many=True, read_only=True)
    username      = serializers.CharField(source='user.username', read_only=True)
    num_items     = serializers.SerializerMethodField()

    class Meta:
        model  = Order
        fields = [
            'id', 'username', 'status', 'total',
            'num_items', 'items', 'created_at', 'updated_at',
        ]
        read_only_fields = ['id', 'total', 'created_at', 'updated_at']

    def get_num_items(self, obj):
        return obj.items.count()


class AddItemSerializer(serializers.Serializer):
    plato_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    def validate_plato_id(self, value):
        try:
            Product.objects.get(pk=value, is_active=True)
        except Product.DoesNotExist:
            raise serializers.ValidationError(
                f'Plato {value} no encontrado o inactivo.'
            )
        return value

    def validate(self, data):
        product = Product.objects.get(pk=data['plato_id'])
        if product.stock < data['quantity']:
            raise serializers.ValidationError(
                f'Stock insuficiente: solo hay {product.stock} unidades disponibles.'
            )
        return data