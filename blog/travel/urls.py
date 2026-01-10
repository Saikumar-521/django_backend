from django.urls import path

# from blog.posts.urls import urlpatterns
from .import views
urlpatterns=[
    path('travels/',views.travels)
]