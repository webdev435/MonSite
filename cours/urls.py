from django.urls import path
from cours.views import cours_list, detail,  contact

urlpatterns = [
    path('', cours_list, name= 'cours_list'),
    #path('category/<slug:slug>/', category_list, name='category_list'),
    path('cours/<slug:slug>/', detail, name="detail"),
    path('contact/', contact, name='contact'),
]