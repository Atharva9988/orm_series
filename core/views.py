
from django.shortcuts import render
from .forms import RatingForm


def index(request):
    if request.method == 'POST':
        form = RatingForm(request.POST)

        if form.is_valid():
            form.save()
            form = RatingForm()

    else:
        form = RatingForm()

    return render(request, 'index.html', {'form': form})
