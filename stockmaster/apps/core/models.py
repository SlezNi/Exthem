from django.db import models


class Warehouse(models.Model):
    name = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    contact_phone = models.CharField(max_length=20)
    work_hours = models.CharField(max_length=120, blank=True)

    def __str__(self):
        return self.name


class StorageZone(models.Model):
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='zones')
    code = models.CharField(max_length=30)
    purpose = models.CharField(max_length=120)
    capacity_tons = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f'{self.warehouse.name} / {self.code}'


class Client(models.Model):
    name = models.CharField(max_length=150)
    company_name = models.CharField(max_length=180, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20)
    city = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name


class ProductCategory(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Product(models.Model):
    category = models.ForeignKey(ProductCategory, on_delete=models.PROTECT, related_name='products')
    name = models.CharField(max_length=150)
    sku = models.CharField(max_length=60, unique=True)
    unit = models.CharField(max_length=30, default='шт.')
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    weight_kg = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class StockOrder(models.Model):
    class Status(models.TextChoices):
        NEW = 'new', 'Нове'
        IN_PROGRESS = 'in_progress', 'В обробці'
        COMPLETED = 'completed', 'Завершене'
        CANCELED = 'canceled', 'Скасоване'

    order_number = models.CharField(max_length=40, unique=True)
    client = models.ForeignKey(Client, on_delete=models.PROTECT, related_name='orders')
    warehouse = models.ForeignKey(Warehouse, on_delete=models.PROTECT, related_name='orders')
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField(auto_now_add=True)
    planned_date = models.DateField(blank=True, null=True)
    comment = models.TextField(blank=True)

    def __str__(self):
        return self.order_number


class OrderItem(models.Model):
    order = models.ForeignKey(StockOrder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='order_items')
    quantity = models.PositiveIntegerField()
    price_at_order = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f'{self.order.order_number} - {self.product.name}'


class Shipment(models.Model):
    class Status(models.TextChoices):
        PLANNED = 'planned', 'Запланована'
        SENT = 'sent', 'Відправлена'
        DELIVERED = 'delivered', 'Доставлена'

    order = models.OneToOneField(StockOrder, on_delete=models.CASCADE, related_name='shipment')
    tracking_number = models.CharField(max_length=60, unique=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PLANNED)
    shipped_at = models.DateTimeField(blank=True, null=True)
    delivered_at = models.DateTimeField(blank=True, null=True)

    def __str__(self):
        return self.tracking_number
