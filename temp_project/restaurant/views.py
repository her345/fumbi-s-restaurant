from django.shortcuts import render, redirect
from .models import Reservation, MenuItem
def home(request):
    return render(request, "restaurant/home.html")


def menu(request):
    menu_items = MenuItem.objects.filter(available=True)
    return render(request, "restaurant/menu.html", {"menu_items": menu_items})

def about(request):
    return render(request, "restaurant/about.html")

def gallery(request):
    return render(request, "restaurant/gallery.html")

def reservation(request):
    return render(request, "restaurant/reservation.html")

def reservation(request):

    if request.method == "POST":

        Reservation.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            guests=request.POST.get("guests"),
            date=request.POST.get("date"),
            time=request.POST.get("time"),
            message=request.POST.get("message"),
        )

        return redirect("reservation_success")

    return render(request, "restaurant/reservation.html")

def reservation(request):

    if request.method == "POST":

        Reservation.objects.create(
            name=request.POST.get("name"),
            email=request.POST.get("email"),
            phone=request.POST.get("phone"),
            guests=request.POST.get("guests"),
            date=request.POST.get("date"),
            time=request.POST.get("time"),
            message=request.POST.get("message"),
        )

        return redirect("reservation_success")

    return render(request, "restaurant/reservation.html")

def reservation_success(request):
    return render(request, "restaurant/reservation_success.html")