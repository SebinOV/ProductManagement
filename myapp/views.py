from django.shortcuts import render,redirect
from .models import Category,product
# from django.http import HttpResponse
from .forms import Categoryform,Productform

# Create your views here.
def homepage(request):
    return render(request,'homepage.html')


def category(request):
    obj=Category.objects.all()
    s=request.GET.get('search')
    if s:
        obj=Category.objects.filter(name__icontains=s)
    return render(request,'categorypage.html',{'form':obj})

def createcategory(request):
    form=Categoryform()
    if request.method=='POST':
        c=Categoryform(request.POST)
        if c.is_valid():
            c.save()
            return redirect('category_page')
    return render(request,'createcategory.html',{'form':form})

def editcategory(request,id):
    obj=Category.objects.get(id=id)
    form=Categoryform(instance=obj)
    if request.method=='POST':
        c=Categoryform(request.POST,instance=obj)
        if c.is_valid():
            c.save()
            return redirect('category_page')
    return render(request,'editcategory.html',{'form':form})


def deletecategory(request,id):
    obj=Category.objects.get(id=id)
    if request.method=='POST':
        obj.delete()
        return redirect('category_page')        
    return render(request,'deletecategory.html',{'form':obj})

def productpage(request):
    obj=product.objects.all()
    cat=Category.objects.all()
    s=request.GET.get('search')
    f=request.GET.get('category')
    if f:
        obj=product.objects.filter(category__id=f)
    if s:
        obj=product.objects.filter(name__startswith=s)
    return render(request,'productpage.html',{'form':obj,'categories':cat})

def productcreate(request):
    obj=Productform()
    if request.method=='POST':
        c=Productform(request.POST,request.FILES)
        if c.is_valid():
            c.save()
            return redirect('product_page')
    return render(request,'productcreate.html',{'form':obj})


def productedit(request,id):
    obj=product.objects.get(id=id)
    form=Productform(instance=obj)
    if request.method=='POST':
        c=Productform(request.POST,instance=obj)
        if c.is_valid():
            c.save()
            return redirect('product_page')
    return render(request,'productedit.html',{'form':form})


def productdelete(request,id):
    obj=product.objects.get(id=id)
    if request.method=='POST':
        obj.delete()
        return redirect('product_page')
    return render(request,'productdelete.html',{'form':obj})