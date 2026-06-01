from django.http import HttpResponse
from datetime import datetime, timedelta
from django.shortcuts import render

def time(request):
    now = datetime.now()
    formatted_date_time = now.strftime("%d.%m.%Y %H:%M:%S")
    return HttpResponse(f"<h1>Поточна дата та час: {formatted_date_time}</h1>")

def multiplication_table(request):
        numbers = list(range(1, 11))
        context = {
            'rows': numbers,
            'cols': numbers,
        }
        return render(request, 'multiplication_table.html', context)

def day_of_the_programmer(request):
    current_year = datetime.now().year
    programmer_date = datetime(current_year, 1, 1) + timedelta(days=255)
    formatted_date = programmer_date.strftime("%d.%m.%Y")
    return HttpResponse(f"День програміста у {current_year} році припадає на: {formatted_date}")

def english(request):
    return render(request, 'english.html')

def français(request):
    return render(request, 'français.html')

def deutsch(request):
    return render(request, 'deutsch.html')

def español(request):
    return render(request, 'español.html')

def form(request):
    context = {}
    if request.method == 'POST':
        context = {
            'first_name': request.POST.get('first_name'),
            'last_name': request.POST.get('last_name'),
            'age': request.POST.get('age'),
            'email': request.POST.get('email'),
            'gender': request.POST.get('gender'),
            'address': request.POST.get('address'),
            'subscribe': request.POST.get('subscribe')
        }
    return render(request, 'form.html', context)