from django.shortcuts import render, get_object_or_404
from .models import Review, Director

def review_list(request):
    sort = request.GET.get('sort', 'title')
    genre = request.GET.get('genre', '')
    q = request.GET.get('q', '').strip()

    reviews = Review.objects.all()

    if genre:
        reviews = reviews.filter(genre=genre)

    if q:
        reviews = reviews.filter(title__contains=q)

    if sort == 'rating':
        reviews = reviews.order_by('-rating')
    elif sort == 'running_time':
        reviews = reviews.order_by('running_time')
    else:
        reviews = reviews.order_by('title')

    return render(request, 'reviews/review_list.html', {
        'reviews': reviews,
        'sort': sort,
        'genre': genre,
        'genres': Review.GENRE_CHOICES,
        'q': q,
    })

def review_detail(request, pk):
    review = get_object_or_404(Review, pk=pk)
    return render(request, 'reviews/review_detail.html', {'review': review})

def director_detail(request, pk):
    director = get_object_or_404(Director, pk=pk)
    return render(request, 'reviews/director_detail.html', {'director': director})