from django.contrib import admin
from .models import Product, Category, Cart, CartItem

# --- Admin pour Category ---
class AdminCategorie(admin.ModelAdmin):
    list_display = ('name', 'date_added')

# --- Admin pour Product ---
class AdminProduct(admin.ModelAdmin):
    list_display = ('title', 'price', 'category', 'date_added')

# --- Admin pour CartItem en inline ---
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0

# --- Admin pour Cart ---
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'created_at', 'total_price')
    inlines = [CartItemInline]

# --- Enregistrer les modèles ---
admin.site.register(Category, AdminCategorie)
admin.site.register(Product, AdminProduct)
admin.site.register(Cart, CartAdmin)
admin.site.register(CartItem)
