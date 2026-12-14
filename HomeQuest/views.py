from decimal import Decimal, InvalidOperation

from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

import HomeQuest
from HomeQuest.models import House, Favorite
from HomeQuest.myforms import HouseForm, RegisterForm


# Create your views here.
def home(request):
    houses = House.objects.all()
    location = request.GET.get("location", "").strip()
    house_type = request.GET.get("type", "").strip()
    max_price = request.GET.get("max_price", "").strip()
    sort = request.GET.get("sort", "recent")

    if location:
        houses = houses.filter(location__icontains=location)
    if house_type in dict(House._meta.get_field("type").choices):
        houses = houses.filter(type=house_type)
    if max_price:
        try:
            price_limit = Decimal(max_price)
            if price_limit > 0:
                houses = houses.filter(price__lte=price_limit)
        except InvalidOperation:
            max_price = ""

    if sort == "price-low":
        houses = houses.order_by("price", "-date_added")
    elif sort == "price-high":
        houses = houses.order_by("-price", "-date_added")
    else:
        sort = "recent"
        houses = houses.order_by("-date_added")

    favorite_house_ids = []

    if request.user.is_authenticated:
        favorite_house_ids = Favorite.objects.filter(user=request.user).values_list('house_id', flat=True)

    return render(request, "homepage.html", {
        "houses": houses,
        "location": location,
        "selected_type": house_type,
        "max_price": max_price,
        "sort": sort,
        "house_types": House._meta.get_field("type").choices,
        "favorite_house_ids": favorite_house_ids,
    })

@login_required
@permission_required('HomeQuest.add_house', raise_exception=True)
def add(request):
    if request.method == "POST":
        form = HouseForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
           # messages.success(request, f" {form.name} successfully added")
            return redirect('home')
    else:
        form = HouseForm()
    return render(request, "add_house.html", {"form": form})


@login_required
@permission_required('HomeQuest.delete_house', raise_exception=True)
def delete_house(request, id):
    house = House.objects.get(id=id)
    house.delete()
    messages.warning(request, f"{house.name} deleted permanently")
    return redirect('home')

@login_required
@permission_required('HomeQuest.change_house', raise_exception=True)
def edit_house(request, id):
    house = House.objects.get(id=id)
    if request.method == "POST":
        form = HouseForm(request.POST, request.FILES, instance=house)
        if form.is_valid():
            form.save()
            messages.success(request, f"{house.name} successfully updated")
            return redirect('home')
    else:
        form =HouseForm(instance=house)
    return render(request, "edit.html", {"form": form})

def details(request, id):
    house = get_object_or_404(House, id=id)

    previous_house = House.objects.filter(
        id__lt=house.id
    ).order_by('-id').first()

    next_house = House.objects.filter(
        id__gt=house.id
    ).order_by('id').first()

    return render(request, 'house_details.html', {
        'house': house,
        'previous_house': previous_house,
        'next_house': next_house,
    })


def signin(request):
    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Successfully logged in")
            return redirect('home')
    else:
            form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})


def signup(request):
    if request.method == "POST":
        form = RegisterForm(data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
            form = RegisterForm()
    return render(request, 'registration/signup.html', {"form": form})


@login_required
def signout(request):
    if request.method == "POST":
        logout(request)
    return redirect('login')

@login_required
@require_POST
def toggle_favorite(request, house_id):
    house = get_object_or_404(House, id=house_id)

    favorite, created = Favorite.objects.get_or_create(
        user=request.user,
        house=house
    )

    if not created:
        favorite.delete()

    return redirect(request.META.get('HTTP_REFERER', 'home'))

@login_required
def my_favorites(request):
    favorites = Favorite.objects.filter(
        user=request.user
    ).select_related('house').order_by('-date_added')

    return render(request, 'favourites.html', {
        'favorites': favorites
    })

def available_homes(request):
    houses = House.objects.filter(is_available=True)

    location = request.GET.get("location", "").strip()
    house_type = request.GET.get("type", "").strip()
    max_price = request.GET.get("max_price", "").strip()
    sort = request.GET.get("sort", "recent")

    if location:
        houses = houses.filter(location__icontains=location)

    if house_type in dict(House._meta.get_field("type").choices):
        houses = houses.filter(type=house_type)

    if max_price:
        try:
            price_limit = Decimal(max_price)
            if price_limit > 0:
                houses = houses.filter(price__lte=price_limit)
        except InvalidOperation:
            max_price = ""

    if sort == "price-low":
        houses = houses.order_by("price", "-date_added")
    elif sort == "price-high":
        houses = houses.order_by("-price", "-date_added")
    else:
        sort = "recent"
        houses = houses.order_by("-date_added")

    favorite_house_ids = []

    if request.user.is_authenticated:
        favorite_house_ids = Favorite.objects.filter(
            user=request.user
        ).values_list('house_id', flat=True)

    return render(request, "available_homes.html", {
        "houses": houses,
        "location": location,
        "selected_type": house_type,
        "max_price": max_price,
        "sort": sort,
        "house_types": House._meta.get_field("type").choices,
        "favorite_house_ids": favorite_house_ids,
    })