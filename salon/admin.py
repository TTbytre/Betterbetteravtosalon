from django.contrib import admin
from .models import Car


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ('brand', 'model_name', 'year', 'price', 'is_holiday_hit')
    list_filter = ('brand', 'is_holiday_hit')
    search_fields = ('brand', 'model_name', 'color')