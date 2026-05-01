from django import forms

from apps.core.models import Client, OrderItem, Product, ProductCategory, Shipment, StockOrder, StorageZone, Warehouse


class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')


class WarehouseForm(StyledModelForm):
    class Meta:
        model = Warehouse
        fields = ['name', 'city', 'address', 'contact_phone', 'work_hours']


class StorageZoneForm(StyledModelForm):
    class Meta:
        model = StorageZone
        fields = ['warehouse', 'code', 'purpose', 'capacity_tons']


class ClientForm(StyledModelForm):
    class Meta:
        model = Client
        fields = ['name', 'company_name', 'email', 'phone', 'city']


class ProductCategoryForm(StyledModelForm):
    class Meta:
        model = ProductCategory
        fields = ['name', 'description']


class ProductForm(StyledModelForm):
    class Meta:
        model = Product
        fields = ['category', 'name', 'sku', 'unit', 'unit_price', 'weight_kg', 'is_active']


class StockOrderForm(StyledModelForm):
    class Meta:
        model = StockOrder
        fields = ['order_number', 'client', 'warehouse', 'status', 'planned_date', 'comment']


class OrderItemForm(StyledModelForm):
    class Meta:
        model = OrderItem
        fields = ['order', 'product', 'quantity', 'price_at_order']


class ShipmentForm(StyledModelForm):
    class Meta:
        model = Shipment
        fields = ['order', 'tracking_number', 'status', 'shipped_at', 'delivered_at']
