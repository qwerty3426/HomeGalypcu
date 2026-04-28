from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Property, District, Apartment
from django.contrib.auth.decorators import login_required

# ... твій існуючий код ...

# НОВІ ФУНКЦІЇ ДЛЯ МЕНЮ
@login_required
def profile(request):
    return render(request, 'properties/profile.html')

def office(request):
    return render(request, 'properties/office.html')

def support_view(request):
    return render(request, 'properties/support.html')

def commerce_view(request):
    return render(request, 'properties/commerce.html')

def about_view(request):
    return render(request, 'properties/about.html')

def home(request):
    properties = Property.objects.all()
    districts = District.objects.all()

    district_id = request.GET.get('district')
    rooms = request.GET.get('rooms')

    if district_id:
        properties = properties.filter(district_id=district_id)
    if rooms:
        properties = properties.filter(details__rooms=rooms)

    return render(request, 'properties/home.html', {
        'properties': properties,
        'districts': districts
    })

def property_detail(request, pk):
    property_item = get_object_or_404(Property, pk=pk)
    apartments = property_item.apartments.all()
    
    # Логіка фільтрації
    rooms = request.GET.get('rooms')
    if rooms:
        apartments = apartments.filter(rooms=rooms)
        
    return render(request, 'properties/detail.html', {
        'property': property_item,
        'apartments': apartments
    })

# --- НОВА ЛОГІКА АВТОРИЗАЦІЇ ---

def register_user(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Одразу авторизуємо після реєстрації
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'properties/register.html', {'form': form})

def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'properties/login.html', {'form': form})

def logout_user(request):
    logout(request)
    return redirect('home')

@login_required
def book_apartment(request, apt_id):
    if request.method == 'POST':
        apartment = get_object_or_404(Apartment, id=apt_id)
        if apartment.is_available:
            apartment.is_available = False
            apartment.save()
    return redirect(request.META.get('HTTP_REFERER', 'home'))