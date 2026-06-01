from django.contrib import admin
from django.urls import path
from main.views import time, multiplication_table, day_of_the_programmer, english, français, deutsch, español, form

urlpatterns = [
    path('admin/', admin.site.urls),
    path('time', time),
    path('table', multiplication_table),
    path('day', day_of_the_programmer),
    path('', english),
    path('fr', français),
    path('de', deutsch),
    path('es', español),
    path('form', form)
]