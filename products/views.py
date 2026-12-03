
from django.shortcuts import render
from rest_framework import generics
from .models import Car
from .serializers import CarSerializer


class CarListView(generics.ListAPIView):
    queryset = Car.objects.all()
    serializer_class = CarSerializer


def car_selection(request):
    return render(request, 'products/car_selection.html')
