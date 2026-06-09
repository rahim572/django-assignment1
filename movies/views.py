from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def movie_list(request):
    return render(request, 'movie_list.html')

def movie_detail(request, movie_id):
    return render(request, 'movie_detail.html')