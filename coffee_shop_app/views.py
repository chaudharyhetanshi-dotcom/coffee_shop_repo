from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Inventory, PriceUpdateLog

def index(request):
    return render(request, "index.html")

#  Home/Menu view
def menu(request):
    coffees = Inventory.objects.all().values()
    return HttpResponse(render(request, 'menu.html', {'coffees': coffees}))


def log_price_update(inventory, new_price):
    PriceUpdateLog.objects.create(
        inventory=inventory,
        new_price=new_price
    )

    
# # Update price view
# def update_price(request):
#     coffee = Inventory.objects.get(id=request.GET.get("name"))
#     if not coffee:
#         return HttpResponse("Coffee not found", status=404)

#     if request.method == "POST":
#         new_price = request.POST.get("new_price")
#         if new_price:
#             new_price = float(new_price)
#             old_price = coffee.price
#             coffee.price = new_price
#             coffee.save()

#             # Log the price update
#             PriceUpdateLog.objects.create(
#                 inventory=coffee,
#                 old_price=old_price,
#                 new_price=new_price
#             )
#         return redirect("menu")  # redirect back to menu page

#     return render(request, "update_price.html", {"coffee": coffee})