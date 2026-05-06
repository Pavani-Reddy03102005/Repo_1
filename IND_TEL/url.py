from django.urls import path
from . import views

urlpatterns = [
    path('hyd/',views.hyd,name='hyd'),
    path('charminar/',views.charminar,name='charminar'),
]