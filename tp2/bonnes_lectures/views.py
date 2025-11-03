from django.shortcuts import render 
from django.http import HttpResponse
from bonnes_lectures.models import Book ,Review,Author
from bonnes_lectures.forms import BookForm ,ReviewForm,AuthorForm
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.shortcuts import redirect




def about(request):
    return HttpResponse(
        "  Application Bonnes Lectures, développée en TP de Framework Web, Université d’Orléans, 2024 ' !"
    )


def welcome(request):
    return render(request, "bonnes_lectures/welcome.html")


def afficher_livre(request, book_id):
    book = Book.objects.get(pk=book_id)
    return render(request, "bonnes_lectures/book.html", {"book": book})


def afficher_touts_les_livre(request):
    books = Book.objects.order_by("id")
    context = {"books": books}
    return render(request, "bonnes_lectures/books.html", context)


def new_book(request):
    if request.method == "POST":
        form = BookForm(request.POST,request.FILES)
        if form.is_valid():
            book = form.save(commit=False)
            book.save()
            return HttpResponseRedirect(f"/book/{book.id}")
    else:
        form = BookForm()
    return render(request, "bonnes_lectures/ajout_livre.html", {"form": form})


def delete_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if request.method == "POST":
        book.delete()
        return redirect("afficher_touts_les_livre")
    return render(
        request, "bonnes_lectures/delete_book_confermation.html", {"book": book}
    )


def alter_book(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if request.method == "POST":
        form = BookForm(request.POST,request.FILES,instance=book)
        form.save()
        return redirect("afficher_livre", book_id=book.id)
    else:
        form = BookForm(instance=book)
        return render(
            request,
            "bonnes_lectures/modifier_book.html",
            {"form": form, "button_label": "Modifier"},
        )
        
        
def new_review(request):
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.save()
            return HttpResponseRedirect(f"/review/{review.id}")
    else:
        form = ReviewForm()
    return render(request, "bonnes_lectures/ajout_review.html", {"form": form})
def afficher_review(request, review_id):
    review =get_object_or_404(Review, pk=review_id)
    return render(request, "bonnes_lectures/review.html", {"review": review})
def afficher_touts_les_review(request):
    reviews = Review.objects.order_by("id")
    context = {"reviews": reviews}
    return render(request, "bonnes_lectures/reviews.html", context)
def delete_review(request, review_id):
    review = get_object_or_404(Review, pk=review_id)
    if request.method == "POST":
        review.delete()
        return redirect("afficher_touts_les_livre")
    return render(
        request, "bonnes_lectures/delete_review_confermation.html", {"review": review}
    )
def alter_review(request, review_id):
    review = get_object_or_404(Review, pk=review_id)
    if request.method == "POST":
        form = ReviewForm(request.POST,instance=review)
        form.save()
        return redirect("afficher_review", review_id=review.id)
    else:
        form = ReviewForm(instance=review)
        return render(
            request,
            "bonnes_lectures/modifier_review.html",
            {"form": form, "button_label": "Modifier"},
        )
        
def afficher_livre_avec_commantaires(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    reviews = Review.objects.filter(book=book)
    return render(request, "bonnes_lectures/book.html", {
        "book": book,
        "reviews": reviews
    })
def new_author(request):
    if request.method == "POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            author = form.save(commit=False)
            author.save()
            return HttpResponseRedirect(f"/author/{author.id}")
    else:
        form = AuthorForm()
    return render(request, "bonnes_lectures/ajout_author.html", {"form": form})
def afficher_author(request, author_id):
    author =get_object_or_404(Author, pk=author_id)
    return render(request, "bonnes_lectures/author.html", {"author": author})
def afficher_touts_les_author(request):
    authors = Author.objects.order_by("id")
    context = {"authors": authors}
    return render(request, "bonnes_lectures/authors.html", context)
def delete_author(request, author_id):
    author = get_object_or_404(Author, pk=author_id)
    if request.method == "POST":
        author.delete()
        return redirect("afficher_touts_les_author")
    return render(
        request, "bonnes_lectures/delete_author_confermation.html", {"author": author}
    )
def alter_author(request, author_id):
    author = get_object_or_404(Author, pk=author_id)
    if request.method == "POST":
        form = AuthorForm(request.POST,instance=author)
        form.save()
        return redirect("afficher_author", author_id=author.id)
    else:
        form = AuthorForm(instance=author)
    return render(
        request,
        "bonnes_lectures/modifier_author.html",
        {"form": form, "button_label": "Modifier"},
    )