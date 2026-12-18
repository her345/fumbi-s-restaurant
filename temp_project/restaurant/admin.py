from django.contrib import admin
from .models import Reservation, MenuItem

@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "phone",
        "guests",
        "date",
        "time",
    )

    list_filter = (
        "date",
        "time",
    )

    search_fields = (
        "name",
        "email",
        "phone",
    )

    ordering = ("date", "time")

admin.site.register(MenuItem) 