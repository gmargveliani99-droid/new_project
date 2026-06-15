from django.http import HttpResponse
from .models import Item

def hello_view(request):
    return HttpResponse("ეს არის მთავარი გვერდი!")

def about_view(request):
    return HttpResponse("This is about page!")

def item_detail_view(request, item_id):
    item = Item.objects.get(id=item_id)
    return HttpResponse(f"{item.name} - {item.description}")
