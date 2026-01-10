from django.urls import path
from .import views
# from blog.blog.urls import urlpatterns
from .import views
urlpatterns =[
    path('add/',views.add),
    path('result/',views.result),
    path('re/',views.re),
    # path('home/',views.home),
    # path('<int:id>/',views.details),
    # path('re/',views.re),
]