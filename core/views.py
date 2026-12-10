
from django.shortcuts import render
from .forms import RestaurantForm


def index(request):
    if request.method == 'POST':
        form = RestaurantForm(request.POST)

        if form.is_valid():
            print(form.cleaned_data)
        else:
            return render(request, 'index.html', {'form': form})

    content = {'form': RestaurantForm()}
    return render(request, 'index.html', {'form': form})