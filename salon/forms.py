from django import forms
from django.core.exceptions import ValidationError
from .models import Car



class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ['brand', 'model_name', 'year', 'color', 'price', 'winter_gift', 'is_holiday_hit', 'image']

    def clean_year(self):
        year = self.cleaned_data['year']
        if year < 1950 or year > 2027:
            raise ValidationError("Укажите год выпуска в диапазоне от 1950 до 2027.")
        return year

    def clean_price(self):
        price = self.cleaned_data['price']
        if price <= 0:
            raise ValidationError("Цена должна быть больше нуля.")
        return price
