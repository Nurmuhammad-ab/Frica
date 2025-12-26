from django.shortcuts import render
from .models import *

# Create your views here.
def index(request):
    title='Frica'
    categories=Category.objects.all()
    products=Product.objects.all()
    categary = Category.objects.filter(title='Computers').first()
    computers = Product.objects.filter(category=categary) if categary else Product.objects.none()

    malumotlar={
        'title':title,
        'category':categories,
        'categorys':categary,
        'products':products,
        'computers':computers
    }
    return render(request, 'index.html', context=malumotlar)
def computers(request):
    title = 'Computers'
    malumotlar={
        'title':title
    }
    return render(request,'computers.html',context=malumotlar)
def contact(request):
    title = 'Contact'
    malumotlar={
        'title':title
    }
    return render(request,'contact.html',context=malumotlar)
def mans_clothes(request):
    title = 'Mans_Clothes'
    malumotlar={
        'title':title
    }
    return render(request,'mans_clothes.html',context=malumotlar)
def womans_clothes(request):
    title = 'Woman_Clothes'
    malumotlar={
        'title':title
    }
    return render(request,'womans_clothes.html',context=malumotlar)