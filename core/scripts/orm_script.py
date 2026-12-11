from django.contrib.auth.models import User
from core.models import Restaurant, Rating, Sale
from django.utils import timezone
from django.db import connection
from pprint import pprint

def run():
    restaurant = Restaurant()
    restaurant.name = 'Bangalore Delights'
    restaurant.date_opened = timezone.now().date()
    restaurant.restaurant_type = Restaurant.TypeChoices.INDIAN
    restaurant.longitude = 12.9716
    restaurant.latitude = 77.5946
    restaurant.save()

    print(connection.queries)