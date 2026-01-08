from django.shortcuts import render,redirect
from .models import Shoedetail


# Create your views here.
def display(request):
    obj = Shoedetail.objects.all()
    return render(request,'index.html',{'shoe':obj})
def admin_panel(request):
    return render(request,'admin-panel.html')
def insertt(request):
    i=request.POST.get('id')
    s=request.POST.get('ss')
    c=request.POST.get('cc')
    p=request.POST.get('pp')
    a=request.POST.get('aa')
    shoe=Shoedetail(Id = i, Size = s ,Color = c,Price = p,Availability = a)
    shoe.save()
    return redirect('/home')
def editcourse(request,Ids):
    obj=Shoedetail.objects.get(Id=Ids)
    return render(request,'editcourse.html',{'shoe':obj})
def savecourse(request,Id):
    obj=Shoedetail.objects.get(Id=Id)
    obj.Size=request.POST.get('Size')
    obj.Color=request.POST.get('Color')
    obj.Price=request.POST.get('Price')
    obj.Availability=request.POST.get('Availability')
    obj.save()
    return redirect('/home')
def deletecourse(request, Id):
    obj=Shoedetail.objects.get(pk=Id)
    obj.delete()
    return redirect('/home')
