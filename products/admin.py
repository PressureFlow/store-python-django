from django.contrib import admin

from products.models import Product, ProductCategory, Basket
admin.site.register(ProductCategory)

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'quantity')
    list_filter = ('category',)
    fields = ('name', 'description','category','image', ('price', 'quantity'))
    search_fields = ('name','description','category')
    ordering = ('name',)

class BasketAdmin(admin.TabularInline):
    model = Basket
    fields = ('product', 'quantity')
    extra = 0
