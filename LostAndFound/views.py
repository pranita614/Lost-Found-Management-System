from django.shortcuts import render,redirect
from apps.found.models import Item
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.templatetags.static import static 
from django.views.decorators.cache import never_cache
import random

@never_cache 
@login_required (login_url="accounts:user_login")
def home(request):
    images=[
        "images/banner/banner1.avif",
        "images/banner/banner2.avif",
        "images/banner/banner3.avif",
        "images/banner/banner4.avif",
        "images/banner/banner5.avif",
        "images/banner/banner7.jpg",
        "images/banner/banner6.jpg",

    ]
    selected_image = random.choice(images)
    selected_image_url = static(selected_image)
    print(selected_image)
    items = Item.objects.order_by('-id')[:3]
    return render(request, 'home.html',{"items":items,"selected_image":selected_image_url})

@never_cache
@login_required (login_url="accounts:user_login")
def foundLostItems(request):
    items = Item.objects.all()  
    return render(request,'foundLostItem.html',{"items":items})

@never_cache
def reportFound(request):
    return render(request, 'reportFound.html' )


def logout_view(request):
    logout(request)
    return redirect('accounts:user_login')

@login_required
def search(request):
    query = request.GET.get('query',' ')
    items = Item.objects.filter(item_name__icontains=query)
    return render(request,'foundLostItem.html',{'items':items,"query":query})


# def banner_img(request):
    