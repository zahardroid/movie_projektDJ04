from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Film
from .forms import FilmForm


def add_film(request):
    """Страница для добавления нового фильма"""
    if request.method == 'POST':
        form = FilmForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Фильм успешно добавлен!')
            return redirect('film_list')
    else:
        form = FilmForm()
    
    return render(request, 'films/add_film.html', {'form': form})


def film_list(request):
    """Страница со списком всех фильмов"""
    films = Film.objects.all()
    return render(request, 'films/film_list.html', {'films': films})

