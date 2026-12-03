
from django.contrib import admin
from django.urls import path, include
from products.views import car_selection

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('products.urls')),
    path('', car_selection, name='home'),
]
