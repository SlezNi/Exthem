from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from apps.core.forms import ClientForm, OrderItemForm, ProductCategoryForm, ProductForm, ShipmentForm, StockOrderForm, StorageZoneForm, WarehouseForm
from apps.core.models import Client, OrderItem, Product, ProductCategory, Shipment, StockOrder, StorageZone, Warehouse


def welcome_view(request):
    return render(request, 'core/welcome.html')


def about_view(request):
    return render(request, 'about-project.html')


def _handle_model_page(request, form_class, queryset, template_name, title, subtitle, table_headers, row_builder, redirect_name):
    form = form_class(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect(redirect_name)
    rows = [row_builder(item) for item in queryset]
    return render(request, template_name, {'title': title, 'subtitle': subtitle, 'form': form, 'table_headers': table_headers, 'rows': rows})


@login_required
def warehouse_view(request):
    return _handle_model_page(
        request,
        WarehouseForm,
        Warehouse.objects.all(),
        'core/model_page.html',
        'Склади',
        'База складських приміщень',
        ['Назва', 'Місто', 'Адреса', 'Телефон', 'Графік'],
        lambda item: (item.name, item.city, item.address, item.contact_phone, item.work_hours),
        'warehouse',
    )


@login_required
def storage_zone_view(request):
    return _handle_model_page(
        request,
        StorageZoneForm,
        StorageZone.objects.select_related('warehouse').all(),
        'core/model_page.html',
        'Зони зберігання',
        'Прив’язка зон до складів',
        ['Склад', 'Код', 'Призначення', 'Місткість, т'],
        lambda item: (item.warehouse.name, item.code, item.purpose, item.capacity_tons),
        'storage_zone',
    )


@login_required
def client_view(request):
    return _handle_model_page(
        request,
        ClientForm,
        Client.objects.all(),
        'core/model_page.html',
        'Клієнти',
        'Клієнти, які оформлюють замовлення',
        ['Назва', 'Компанія', 'Email', 'Телефон', 'Місто'],
        lambda item: (item.name, item.company_name, item.email, item.phone, item.city),
        'client',
    )


@login_required
def category_view(request):
    return _handle_model_page(
        request,
        ProductCategoryForm,
        ProductCategory.objects.all(),
        'core/model_page.html',
        'Категорії товарів',
        'Класифікація товарів на складі',
        ['Назва', 'Опис'],
        lambda item: (item.name, item.description),
        'category',
    )


@login_required
def product_view(request):
    return _handle_model_page(
        request,
        ProductForm,
        Product.objects.select_related('category').all(),
        'core/model_page.html',
        'Товари',
        'Товарні позиції у складі',
        ['Категорія', 'Назва', 'SKU', 'Одиниця', 'Ціна', 'Вага', 'Активний'],
        lambda item: (item.category.name, item.name, item.sku, item.unit, item.unit_price, item.weight_kg, 'Так' if item.is_active else 'Ні'),
        'product',
    )


@login_required
def order_view(request):
    return _handle_model_page(
        request,
        StockOrderForm,
        StockOrder.objects.select_related('client', 'warehouse').all(),
        'core/model_page.html',
        'Замовлення',
        'Оформлені замовлення клієнтів',
        ['Номер', 'Клієнт', 'Склад', 'Статус', 'Планова дата', 'Коментар'],
        lambda item: (item.order_number, item.client.name, item.warehouse.name, item.get_status_display(), item.planned_date or '', item.comment),
        'stock_order',
    )


@login_required
def order_item_view(request):
    return _handle_model_page(
        request,
        OrderItemForm,
        OrderItem.objects.select_related('order', 'product').all(),
        'core/model_page.html',
        'Позиції замовлень',
        'Склад товарів у замовленнях',
        ['Замовлення', 'Товар', 'Кількість', 'Ціна'],
        lambda item: (item.order.order_number, item.product.name, item.quantity, item.price_at_order),
        'order_item',
    )


@login_required
def shipment_view(request):
    return _handle_model_page(
        request,
        ShipmentForm,
        Shipment.objects.select_related('order').all(),
        'core/model_page.html',
        'Відвантаження',
        'Статуси доставки замовлень',
        ['Замовлення', 'Трек-номер', 'Статус', 'Відправлено', 'Доставлено'],
        lambda item: (item.order.order_number, item.tracking_number, item.get_status_display(), item.shipped_at or '', item.delivered_at or ''),
        'shipment',
    )
