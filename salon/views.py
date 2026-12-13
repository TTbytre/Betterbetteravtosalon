from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView, LogoutView
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CarForm
from .models import Car


def is_admin_user(user):
    return user.is_authenticated and user.is_active and (user.is_staff or user.is_superuser)


admin_required = user_passes_test(is_admin_user, login_url='login')


class SalonLoginView(LoginView):
    template_name = 'salon/login.html'


class SalonLogoutView(LogoutView):
    next_page = 'car_list'


def register_view(request):
    if request.user.is_authenticated:
        return redirect('car_list')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Аккаунт создан! Добро пожаловать в новогодний BetterBetterAvtosalon!")
            return redirect('car_list')
    else:
        form = UserCreationForm()
    return render(request, 'salon/register.html', {'form': form})


def car_list(request):
    cars_qs = Car.objects.all()
    brand_query = request.GET.get('brand', '').strip()
    if brand_query:
        cars_qs = cars_qs.filter(brand__icontains=brand_query)

    paginator = Paginator(cars_qs, 6)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'brand_query': brand_query,
        'total_cars': cars_qs.count(),
        'holiday_hits': cars_qs.filter(is_holiday_hit=True).count(),
    }
    return render(request, 'salon/car_list.html', context)


def car_detail(request, pk):
    car = get_object_or_404(Car, pk=pk)
    return render(request, 'salon/car_detail.html', {'car': car})


def winter_games(request):
    return render(request, 'salon/winter_games.html')


@admin_required
def car_create(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Новое авто добавлено в новогодний каталог!")
            return redirect('car_list')
    else:
        form = CarForm()
    return render(request, 'salon/car_form.html', {'form': form, 'title': 'Добавить авто 🎄'})


@admin_required
def car_update(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, "Данные автомобиля обновлены!")
            return redirect('car_detail', pk=car.pk)
    else:
        form = CarForm(instance=car)
    return render(request, 'salon/car_form.html', {'form': form, 'title': 'Изменить авто ✨'})


@admin_required
def car_delete(request, pk):
    car = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        car.delete()
        messages.success(request, "Автомобиль удалён из салона.")
        return redirect('car_list')
    return render(request, 'salon/car_confirm_delete.html', {'car': car})