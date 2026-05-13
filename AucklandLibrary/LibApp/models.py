from django.db import models

# Create your models here.
class Book(models.Model):
    book_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    total_copies = models.IntegerField()
    img = models.ImageField(upload_to='book_images/', null=True, blank=True)

    def __str__(self):
        return f'{self.title} by {self.author}'