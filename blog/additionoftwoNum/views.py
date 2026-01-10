from django.shortcuts import render
from django.http import HttpResponseRedirect
# Create your views here.
def add(request):
    return render(request,'add.html')

def result(request):
    val1=request.GET.get('num1')
    val2=request.GET.get('num2')
    res= int(val1) + int(val2)
    return render(request,'add.html',{'res':res})
def re(request):
    return HttpResponseRedirect('additionoftwoNum/')