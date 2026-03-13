from django.shortcuts import get_object_or_404, redirect, render

from.forms import bookForm,AuthorForm
from.models import Book,Author

from django.core.paginator import Paginator

# Create your views here.
def home(request):
    library=Book.objects.all()
    authors=Author.objects.all()
    a=request.GET.get('search')
    f=request.GET.get('filter')
    if f:
        library=Book.objects.filter(author__id=f)
    if a:
        library=Book.objects.filter(title__icontains=a)
    paginator = Paginator(library, 3)   # 5 records per page

    page_number = request.GET.get('page')   # get page number from URL

    page_obj = paginator.get_page(page_number)

    return render(request,'home.html',{"page_obj":page_obj,"A":authors})


def add_author(request):
    form=AuthorForm()
    if request.method=="POST":
        form=AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request,'form.html',{"form":form,"title":"ADD AUTHOR"})    



def add_book(request):
    form=bookForm()
    if request.method=="POST":
        form=bookForm(request.POST)
        if form.is_valid():
            form.save()   
            return redirect('home')
    return render(request,"form.html",{"form":form,"title":"ADD BOOK"})



def edit_book(request,id):
    bok=Book.objects.get(id=id)
    form=bookForm(instance=bok)
    if request.method=="POST":
        form=bookForm(request.POST,instance=bok)
        if form.is_valid():
            form.save()
            return redirect('home')
    
    return render(request,"form.html",context={"form":form})


def delete_book(request,id): 
    bo=get_object_or_404(Book,id=id)
    bo.delete()
    return redirect('home')


