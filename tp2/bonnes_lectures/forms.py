
from django.forms import ModelForm
from bonnes_lectures.models import Book ,Review,Author

class BookForm(ModelForm):
    class Meta:
        model=Book
        fields=["title","author","publisher","year","isbn","backCover","cover","image"]
        labels = {
            "title":"Titre",
            "author":"Auteur",
            "publisher":"Maison d'édition",
            "year":"Année de publication",
            "isbn":"ISBN",
            "backCover":"Texte du quatrième de couverture",
            "cover":"Cochez si l'image de couverture est dispo",
            'image':"Inserez votre image",
                }
        
class ReviewForm(ModelForm):
    class Meta:
        model = Review
        fields = ["book", "text", "rating"]
        labels = {
            "book": "Livre concerné",
            "text": "Votre avis",
            "rating": "Note (1 à 5)",
        }
class AuthorForm(ModelForm):
    class Meta:
        model= Author
        fields=["first_name","last_name"]
        labels = {
            "first_name": "Prénom",
            "last_name": "Nom",
        }
