from django.contrib import admin
from .models import Inventory, PriceUpdateLog

admin.site.register(Inventory)
admin.site.register(PriceUpdateLog)
