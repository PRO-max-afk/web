# from django.http import HttpResponse
from django.shortcuts import render
from .forms import BookingForm
from .models import Menu



# Create your views here.
def home(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def book(request):
    form = BookingForm()
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
    context = {'form':form}
    return render(request, 'book.html', context)

# Add your code here to create new views
def menu(request):
    ## mostafa notes: this methode help us to store data pass to the html files
    menu_data= Menu.objects.all()
    return render(request, 'menu.html', {'menu' : menu_data})

def display_menu_item(request, pk=None):
    if pk:
        menu_item= Menu.objects.get(pk=pk)
    else:
        menu_item= ""
    ## mostafa notes: this is for tacking the requests
    return render(request, 'menu_item.html', {'menu_item' : menu_item})
