from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    name = models.CharField(max_length=200)
    date_added = models.DateTimeField(auto_now_add=True)  # auto_now_add pour la création

    class Meta:
        ordering = ['-date_added']
        verbose_name_plural = "Catégories"

    def __str__(self):
        return self.name


class Product(models.Model):
    title = models.CharField(max_length=200)
    price = models.FloatField()
    description = models.TextField(blank=True)
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    image = models.CharField(max_length=5000, blank=True)  # tu peux mettre URL
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date_added']

    def __str__(self):
        return self.title


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def total_price(self):
        """Calcule le total du panier."""
        return sum(item.total_price() for item in self.items.all())

    def total_items(self):
        """Compte le nombre total d'articles."""
        return sum(item.quantity for item in self.items.all())

    def __str__(self):
        return f"Panier {self.id} - {self.user.username if self.user else 'Invité'}"


class CartItem(models.Model):
    cart = models.ForeignKey(Cart, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def total_price(self):
        """Prix total pour cet item (quantité * prix unitaire)."""
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.product.title} x {self.quantity}"
