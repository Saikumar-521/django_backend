from django.shortcuts import render
from .models import  Travels
# Create your views here.
def travels(request):
     tr1=Travels()
     tr1.name='Siddipet'
     tr1.description='Komatta cheruvu'
     tr1.price=150
     tr1.img="https://tse3.mm.bing.net/th/id/OIP.A-InSR_5edSPRVuRfYT3MQHaFL?pid=Api&P=0&h=180"

     tr2 = Travels()
     tr2.name = 'Hyderabad'
     tr2.description = 'Charminar'
     tr2.price = 150
     tr1.img = "https://tse1.mm.bing.net/th/id/OIP.MSGoz4Mwni6YfQQl8e5feAHaE8?pid=Api&P=0&h=180"

     tr3 = Travels()
     tr3.name = 'Vizag'
     tr3.description = 'RK Beach'
     tr3.price = 150
     tr1.img = "https://tse3.mm.bing.net/th/id/OIP.C5Q7KUpWZeqGUtqw-ok8lAHaEo?pid=Api&P=0&h=180"
     travel=[tr1,tr2,tr3]
     return render(request,'travels.html',{'travel':travel})