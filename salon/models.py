from django.db import models

class Car(models.Model):
    brand = models.CharField("Марка", max_length=100)
    model_name = models.CharField("Модель", max_length=100)
    year = models.IntegerField("Год выпуска")
    color = models.CharField("Цвет", max_length=50)
    price = models.DecimalField("Цена", max_digits=12, decimal_places=2)
    winter_gift = models.CharField("Новогодний подарок", max_length=200, default="Зимняя резина + ёлочка")
    is_holiday_hit = models.BooleanField("Новогодний хит", default=False)
    image = models.ImageField("Фото автомобиля", upload_to="cars/", blank=True, null=True)

    def __str__(self):
        return f"{self.brand} {self.model_name} ({self.year})"