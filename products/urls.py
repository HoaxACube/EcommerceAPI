
from django.urls import path
from .views import CarListView, car_selection

urlpatterns = [
    path('', car_selection, name='car-selection'),
    path('cars/', CarListView.as_view(), name='car-list'),
]
