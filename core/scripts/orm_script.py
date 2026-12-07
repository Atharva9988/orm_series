from core.models import Restaurant, Rating, Sales
from django.utils import timezone

def run():

    restaurants = Restaurant.objects.all()
    print(restaurants)