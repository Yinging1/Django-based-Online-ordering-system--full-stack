from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from .models import *


def index(request):
    # return HttpResponse("Hello, world. You're at the index.")
    return render(request, 'index.html')
    
# Create your views here.
def login(request):
    # return HttpResponse("Hello, world. You're at the index.")
    return render(request, 'login.html')

def menu(request):
    # return HttpResponse("Hello, world. You're at the index.")
    items = MenuItems.objects.all()
    return render(request, 'menu.html', {'items': items})

def order(request):
    # return HttpResponse("Hello, world. You're at the index.")
    return render(request, 'order.html')

def qrcode(request):
    # return HttpResponse("Hello, world. You're at the index.")
    return render(request, 'qrcode.html')

def restaurant_details(request,restaurant_id):
    print(restaurant_id)
    try:
        restaurant = Restaurant.objects.get(id=restaurant_id)
        tables = Table.objects.filter(restaurant=restaurant)
        print(tables)
        # if not restaurant:
        #     return HttpResponse("No such ID.")
    except Exception as e:
        print(e)
        return HttpResponse("No such ID.") 
        
    print(restaurant)
    print(restaurant.location)
    return render(request, 'restaurant_details.html', {'restaurant':restaurant, 'tables':tables})

def menu_view(request, restaurant_id, table_number):
    restaurant = Restaurant.objects.get(id=restaurant_id)
    menus = Menu.objects.filter(restaurant=restaurant).prefetch_related("items")
    print(menus)
    return render(request, 'menu.html', {
        'menus': menus,
        'restaurant_id': restaurant_id,
        'table_number': table_number
    })

def create_order(request):
    print("in")
    table_number = request.POST.get('table_number')
    restaurant_id = request.POST.get('restaurant_id')
    print(table_number,restaurant_id)
    print(request.POST.items()) 
    
    restaurant = get_object_or_404(Restaurant, id=restaurant_id)
    table = get_object_or_404(Table, restaurant=restaurant, table_number=table_number)
    order = Order.objects.create(
        
        # restaurant=restaurant,
        table=table,
        status='PENDING',
        total_price=0
    )
    for key, value in request.POST.items():
        if key.startswith('quantity_'):
            try:
                item_id = key.replace('quantity_', '')
                quantity = int(value)
                
                if quantity > 0:
                    menu_item = get_object_or_404(MenuItem, id=item_id)
                    item_price = menu_item.price
                    print(menu_item)
                    print(quantity)
                    OrderItem.objects.create(
                        order=order,
                        item=menu_item,
                        quantity=quantity,
                        tabele=table
                        # item_price=item_price
                    )
            except (ValueError, MenuItem.DoesNotExist):
                continue

