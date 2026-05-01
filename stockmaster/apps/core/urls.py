from django.urls import path

from apps.core import views as core_views

urlpatterns = [
    path('', core_views.welcome_view, name='welcome'),
    path('about/', core_views.about_view, name='about_project'),
    path('warehouses/', core_views.warehouse_view, name='warehouse'),
    path('storage-zones/', core_views.storage_zone_view, name='storage_zone'),
    path('clients/', core_views.client_view, name='client'),
    path('categories/', core_views.category_view, name='category'),
    path('products/', core_views.product_view, name='product'),
    path('orders/', core_views.order_view, name='stock_order'),
    path('order-items/', core_views.order_item_view, name='order_item'),
    path('shipments/', core_views.shipment_view, name='shipment'),
]
