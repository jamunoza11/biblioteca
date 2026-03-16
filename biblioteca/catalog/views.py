from django.shortcuts import render, get_object_or_404, redirect
from .models import Book
from .forms import BookForm
from loans.models import Loan

def book_list(request):
    books = Book.objects.all()

    for book in books:
        book.is_loaned = Loan.objects.filter(
            book=book,
            returned=False   # o el campo que tengas
        ).exists()

    return render(request, 'catalog/book_list.html', {'books': books})


def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)

    loan = Loan.objects.filter(
        book=book,
        returned=False
    ).first()

    return render(request, 'catalog/book_detail.html', {
        'book': book,
        'loan': loan
    })

def book_create(request):
    form = BookForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'catalog/book_form.html', {'form': form})


def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)
    form = BookForm(request.POST or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('book_list')
    return render(request, 'catalog/book_form.html', {'form': form})


def book_delete(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect('book_list')
    return render(request, 'catalog/book_confirm_delete.html', {'book': book})
