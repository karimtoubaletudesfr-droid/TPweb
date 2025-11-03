from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator

class Author(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
def default_Author():
    author, created = Author.objects.get_or_create(
        first_name="auteurinconnu",
        defaults={
            "last_name": "????",
        }
    )
    return author.id    
class Book(models.Model) :

    title = models.CharField(max_length=300)
    author = models.ForeignKey(
        'Author',
        on_delete=models.CASCADE,
        default=default_Author
    )
    year = models.IntegerField()
    body = models.TextField() 
    publisher = models.CharField(max_length=100)
    isbn = models.CharField(max_length=40, unique=True)
    backCover = models.CharField(max_length=500, blank=True)
    cover = models.BooleanField(default=False)
    image = models.ImageField(upload_to='images_livres/', blank=True, null=True)
    def __str__ ( self ) :
        return self.title

#Question 3. Ajouter un modèle Review qui comprend une date de publication, le texte de l’avis
#et enfin une note de 1 à 5. L’avis concerne un livre donné.

def default_Book():
    book, created = Book.objects.get_or_create(
        title="Livre inconnu",
        defaults={
            "publisher": "Inconnu",
            "year": 2000,
            "isbn": "0000000000",
            "backCover": "Livre créé automatiquement pour les avis sans livre.",
            "cover": False,
        }
    )
    return book.id
class Review(models.Model):
    publication_date = models.DateTimeField(default=timezone.now)
    text = models.TextField()
    rating = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    book = models.ForeignKey(
        'Book',
        on_delete=models.CASCADE,
        default=default_Book
    )

    def __str__(self):
        return f"Avis {self.rating}/5 sur {self.book}"