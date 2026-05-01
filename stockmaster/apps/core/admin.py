from django.contrib import admin

from apps.core.models import Client, OrderItem, Product, ProductCategory, Shipment, StockOrder, StorageZone, Warehouse


@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ('name', 'city', 'contact_phone', 'work_hours')
    search_fields = ('name', 'city', 'address')


@admin.register(StorageZone)
class StorageZoneAdmin(admin.ModelAdmin):
    list_display = ('code', 'warehouse', 'purpose', 'capacity_tons')
    list_filter = ('warehouse',)
    search_fields = ('code', 'purpose')
    autocomplete_fields = ('warehouse',)


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('name', 'company_name', 'email', 'phone', 'city')
    search_fields = ('name', 'company_name', 'email', 'phone')


@admin.register(ProductCategory)
class ProductCategoryAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'sku', 'category', 'unit_price', 'is_active')
    list_filter = ('category', 'is_active')
    search_fields = ('name', 'sku')
    autocomplete_fields = ('category',)


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    autocomplete_fields = ('product',)


@admin.register(StockOrder)
class StockOrderAdmin(admin.ModelAdmin):
    list_display = ('order_number', 'client', 'warehouse', 'status', 'planned_date', 'created_at')
    list_filter = ('status', 'warehouse')
    search_fields = ('order_number', 'client__name')
    autocomplete_fields = ('client', 'warehouse')
    inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'product', 'quantity', 'price_at_order')
    search_fields = ('order__order_number', 'product__name')
    autocomplete_fields = ('order', 'product')


@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ('order', 'tracking_number', 'status', 'shipped_at', 'delivered_at')
    list_filter = ('status',)
    search_fields = ('tracking_number', 'order__order_number')
    autocomplete_fields = ('order',)
