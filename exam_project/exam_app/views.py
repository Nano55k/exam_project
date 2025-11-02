from django.shortcuts import render

# Create your views here.

from django.shortcuts import render

def home_view(request):
    return render(request, 'home.html')

def films_view(request):
    films = [
        {'title': 'Joker', 'imdb': 8.5},
        {'title': 'Inception', 'imdb': 9.1},
        {'title': 'Titanic', 'imdb': 7.8},
        {'title': 'Avatar', 'imdb': 7.9},
        {'title': 'Interstellar', 'imdb': 8.6},
    ]
    context = {'films': films}
    return render(request, 'films.html', context)
