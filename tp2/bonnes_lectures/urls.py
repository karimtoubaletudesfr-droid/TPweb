from django.contrib import admin
from django.urls import path
from . import views 

urlpatterns = [
    path('about/', views.about,name="about"),
    path("welcome/", views.welcome, name="welcome"),
    path ( "book/<int:book_id>" , views.afficher_livre_avec_commantaires , name = "afficher_livre" ),
    path ( "books/" ,views.afficher_touts_les_livre, name= "afficher_touts_les_livre"),
    path ( "new_book/" ,views.new_book, name= "new_book"),
    path ( "delete_book/<int:book_id>" , views.delete_book , name = "delete_book" ),
    path ( "alter_book/<int:book_id>" , views.alter_book , name = "alter_book" ),
    path ( "new_review/" ,views.new_review, name= "new_review"),
    path ( "reviews/" ,views.afficher_touts_les_review, name= "afficher_touts_les_review"),
    path ( "review/<int:review_id>" , views.afficher_review , name = "afficher_review" ),
    path ( "delete_review/<int:review_id>" , views.delete_review , name = "delete_review" ),
    path ( "alter_review/<int:review_id>" , views.alter_review , name = "alter_review" ),
    path ( "new_author/" ,views.new_author, name= "new_author"),
    path ( "authors/" ,views.afficher_touts_les_author, name= "afficher_touts_les_author"),
    path ( "author/<int:author_id>" , views.afficher_author , name = "afficher_author" ),
    path ( "delete_author/<int:author_id>" , views.delete_author , name = "delete_author" ),
    path ( "alter_author/<int:author_id>" , views.alter_author , name = "alter_author" ),
]

