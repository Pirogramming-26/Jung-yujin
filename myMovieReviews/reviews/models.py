from django.db import models


class Director(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Review(models.Model):
    GENRE_CHOICES = [
        ('action', 'Action'),
        ('drama', 'Drama'),
        ('comedy', 'Comedy'),
        ('romance', 'Romance'),
        ('sf', 'SF'),
        ('animation', 'Animation'),
    ]

    title = models.CharField(max_length=100)
    release_year = models.IntegerField()
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews',
    )
    actors = models.CharField(max_length=200)
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES)
    rating = models.DecimalField(max_digits=2, decimal_places=1)
    running_time = models.PositiveIntegerField()
    content = models.TextField()
    poster = models.URLField(max_length=500, blank=True)

    def __str__(self):
        return self.title

    def running_time_display(self):
        hours = self.running_time // 60
        minutes = self.running_time % 60
        return f'{hours}시간 {minutes}분'