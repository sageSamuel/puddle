from django.shortcuts import render, get_object_or_404

from core.forms import SignUpForm
from .models import Item
# Create your views here.
def detail(request, pk):
    item = get_object_or_404(Item, pk=pk)
    related_items = Item.objects.filter(category=item.category,is_sold=False).exclude(pk=item.pk)[:3]
    
    
    return render(request, "item/detail.html", {"item": item
       , "related_items": related_items})
    
    def signup(request):
        form = SignUpForm()
        
        return render(request, "core/signup.html", {"form": form})  