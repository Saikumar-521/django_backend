from django.urls import path
from .import views
# from blog.blog.urls import urlpatterns

urlpatterns =[
    path('home/',views.home),
    path('<int:id>/',views.details),
    path('re/',views.re),
]