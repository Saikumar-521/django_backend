from django.http import HttpResponse,HttpResponseNotFound,HttpResponseRedirect
from django.shortcuts import render

posts=[
    {
        'id':1,
        'obname':'Html',
        'details':'it is used to create static web page'
    },
    {
        'id':2,
        'obname':'CSS',
        'details':'used to apply the styles for the webpage'
    },
    {
        'id':3,
        'obname':'JS',
        'details':'used to provide action on static pages'
    }
]

# Create your views here.
def home(request):
    html=''
    for post in posts:
        html+=(f'''
        <a href=\'posts/{post}\'><h1>{post["id"]} {post['obname']}</h1> </a>
        <p>{post["details"]}</p>''')
    return HttpResponse(html)

def details(request,id):
    html=''
    for post in posts:
        if post['id']==id:
            html+=(f'''
            <h1>{post["id"]}--{post['obname']}</h1> 
            <p>{post['details']}</p>''')
            return HttpResponse(html)
        else:
            return HttpResponseNotFound('the number you entered invalid')

def re(request):
    return HttpResponseRedirect('https://www.google.com/')
