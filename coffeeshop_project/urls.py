"""
URL configuration for coffeeshop_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include  
from coffee_shop_app import views  
urlpatterns = [
    path('admin/', admin.site.urls),      
    path('', views.index, name='index'),  # Home page
    path('menu/', views.menu, name='menu'),  # Menu page 
   # path('', include('coffee_app.urls')),  
    path('see_inve/<int:pk>/', views.log_price_update, name="see_inventory"),
    # path('delete/<int:pk>/', views.delete_inventory, name="delete_inventory"),

]
# from coffee_shop_app.models import Inventory
# inventory_items = Inventory.objects.all().values()