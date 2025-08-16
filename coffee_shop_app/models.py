
from django.db import models

class Inventory(models.Model):
    name = models.CharField(max_length=255)
    price = models.FloatField()
    quantity = models.IntegerField()
    image = models.CharField(max_length=5000000000000, blank=True, null=True)

    def __str__(self):
        return f"{self.name} {self.price} ({self.quantity})"

class PriceUpdateLog(models.Model):
    inventory = models.ForeignKey(Inventory, on_delete=models.CASCADE, related_name='price_updates')
    old_price = models.FloatField()
    new_price = models.FloatField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Price update for {self.inventory.name}: {self.old_price} -> {self.new_price} at {self.updated_at}"