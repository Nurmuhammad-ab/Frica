from django.urls import path
from .views import index, computers, contact, mans_clothes, womans_clothes
urlpatterns=[
    path('', index, name='index'),
    path('computers', computers, name='computers'),
    path('contact', contact, name='contact'),
    path('mans_clothes', mans_clothes, name='mans_clothes'),
    path('womans_clothes', womans_clothes, name='womans_clothes')
]