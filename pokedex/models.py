from django.db import models

class Artist(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    birth_date = models.DateField()
    level = models.IntegerField(default=1)
    picture = models.ImageField(upload_to='artists/', null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Album(models.Model): 
    MUSIC_TYPES = [
        ('Pop', 'Pop'),
        ('Rock', 'Rock'),
        ('Reguetón', 'Reguetón'),
        ('Electrónica', 'Electrónica'),
    ]

    name = models.CharField(max_length=100)
    type = models.CharField(max_length=30, choices=MUSIC_TYPES)
    weight = models.IntegerField()
    height = models.IntegerField()
    image = models.ImageField(upload_to='albums/', null=True, blank=True)
    artist = models.ForeignKey(
        Artist,
        related_name='albums',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return self.name
