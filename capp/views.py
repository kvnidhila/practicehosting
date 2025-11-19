from django.shortcuts import render, redirect
from .models import Sbook
from .forms import Sform
# Create your views here.
def home(request):
    return render(request,"index.html")

def create(request):
    if request.method == "POST":
        frm=Sform(request.POST,request.FILES)
        if frm.is_valid():
            frm.save()
    else:
        frm=Sform()
    return render(request,"create.html",{'frm':frm})

def read(request):
    obj=Sbook.objects.all()
    return render(request,"list.html",{'obj':obj})

def delete(request,pk):
    instance = Sbook.objects.get(pk=pk)
    instance.delete()
    obj = Sbook.objects.all()
    return render(request, 'list.html', {'obj': obj})

def edit(request,pk):
    Instanc_obj = Sbook.objects.get(pk=pk)
    if request.POST:
        frm=Sform(request.POST,request.FILES,instance=Instanc_obj)
        if frm.is_valid():
            frm.save()
            return redirect('read')
    else:
        frm=Sform(instance=Instanc_obj)
    return render(request,'editform.html',{'frm':frm})

