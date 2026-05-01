from datetime import date

from django.test import TestCase

from apps.core.models import (
    Client,
    OrderItem,
    Product,
    ProductCategory,
    Shipment,
    StockOrder,
    StorageZone,
    Warehouse,
)


class WarehouseModelTest(TestCase):
    def setUp(self):
        self.warehouse = Warehouse.objects.create(
            name='Центральний склад',
            city='Черкаси',
            address='вул. Складська, 10',
            contact_phone='+380441234567',
            work_hours='08:00-18:00',
        )

    def test_create(self):
        saved = Warehouse.objects.get(id=self.warehouse.id)
        self.assertEqual(saved.name, 'Центральний склад')

    def test_str(self):
        self.assertEqual(str(self.warehouse), 'Центральний склад')


class StorageZoneModelTest(TestCase):
    def setUp(self):
        self.warehouse = Warehouse.objects.create(
            name='Центральний склад',
            city='Черкаси',
            address='вул. Складська, 10',
            contact_phone='+380441234567',
            work_hours='08:00-18:00',
        )
        self.zone = StorageZone.objects.create(
            warehouse=self.warehouse,
            code='A-01',
            purpose='Палетне зберігання',
            capacity_tons=25.5,
        )

    def test_create(self):
        saved = StorageZone.objects.get(id=self.zone.id)
        self.assertEqual(saved.code, 'A-01')


class ClientModelTest(TestCase):
    def setUp(self):
        self.client = Client.objects.create(
            name='ТОВ Логістик Плюс',
            company_name='Логістик Плюс',
            email='client@example.com',
            phone='+380501112233',
            city='Київ',
        )

    def test_create(self):
        saved = Client.objects.get(id=self.client.id)
        self.assertEqual(saved.email, 'client@example.com')


class ProductCategoryModelTest(TestCase):
    def setUp(self):
        self.category = ProductCategory.objects.create(
            name='Будматеріали',
            description='Товари для будівництва',
        )

    def test_create(self):
        saved = ProductCategory.objects.get(id=self.category.id)
        self.assertEqual(saved.name, 'Будматеріали')


class ProductModelTest(TestCase):
    def setUp(self):
        self.category = ProductCategory.objects.create(
            name='Будматеріали',
            description='Товари для будівництва',
        )
        self.product = Product.objects.create(
            category=self.category,
            name='Цемент М500',
            sku='CEM-500-001',
            unit='мішок',
            unit_price=275.50,
            weight_kg=25,
            is_active=True,
        )

    def test_create(self):
        saved = Product.objects.get(id=self.product.id)
        self.assertEqual(saved.sku, 'CEM-500-001')


class StockOrderModelTest(TestCase):
    def setUp(self):
        self.warehouse = Warehouse.objects.create(
            name='Центральний склад',
            city='Черкаси',
            address='вул. Складська, 10',
            contact_phone='+380441234567',
            work_hours='08:00-18:00',
        )
        self.client = Client.objects.create(
            name='ТОВ Логістик Плюс',
            company_name='Логістик Плюс',
            email='client@example.com',
            phone='+380501112233',
            city='Київ',
        )
        self.order = StockOrder.objects.create(
            order_number='ORD-0001',
            client=self.client,
            warehouse=self.warehouse,
            status=StockOrder.Status.NEW,
            planned_date=date(2026, 4, 15),
            comment='Термінове відвантаження',
        )

    def test_create(self):
        saved = StockOrder.objects.get(id=self.order.id)
        self.assertEqual(saved.order_number, 'ORD-0001')


class OrderItemModelTest(TestCase):
    def setUp(self):
        self.warehouse = Warehouse.objects.create(
            name='Центральний склад',
            city='Черкаси',
            address='вул. Складська, 10',
            contact_phone='+380441234567',
            work_hours='08:00-18:00',
        )
        self.client = Client.objects.create(
            name='ТОВ Логістик Плюс',
            company_name='Логістик Плюс',
            email='client@example.com',
            phone='+380501112233',
            city='Київ',
        )
        self.category = ProductCategory.objects.create(
            name='Будматеріали',
            description='Товари для будівництва',
        )
        self.product = Product.objects.create(
            category=self.category,
            name='Цемент М500',
            sku='CEM-500-001',
            unit='мішок',
            unit_price=275.50,
            weight_kg=25,
            is_active=True,
        )
        self.order = StockOrder.objects.create(
            order_number='ORD-0001',
            client=self.client,
            warehouse=self.warehouse,
            status=StockOrder.Status.NEW,
        )
        self.item = OrderItem.objects.create(
            order=self.order,
            product=self.product,
            quantity=10,
            price_at_order=275.50,
        )

    def test_create(self):
        saved = OrderItem.objects.get(id=self.item.id)
        self.assertEqual(saved.quantity, 10)


class ShipmentModelTest(TestCase):
    def setUp(self):
        self.warehouse = Warehouse.objects.create(
            name='Центральний склад',
            city='Черкаси',
            address='вул. Складська, 10',
            contact_phone='+380441234567',
            work_hours='08:00-18:00',
        )
        self.client = Client.objects.create(
            name='ТОВ Логістик Плюс',
            company_name='Логістик Плюс',
            email='client@example.com',
            phone='+380501112233',
            city='Київ',
        )
        self.order = StockOrder.objects.create(
            order_number='ORD-0001',
            client=self.client,
            warehouse=self.warehouse,
            status=StockOrder.Status.NEW,
        )
        self.shipment = Shipment.objects.create(
            order=self.order,
            tracking_number='TRK-2026-0001',
            status=Shipment.Status.PLANNED,
        )

    def test_create(self):
        saved = Shipment.objects.get(id=self.shipment.id)
        self.assertEqual(saved.tracking_number, 'TRK-2026-0001')
