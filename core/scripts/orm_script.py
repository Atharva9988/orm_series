from django.contrib.auth.models import User
from core.models import Restaurant, Rating, Sales
from django.utils import timezone
from django.db import connection
from pprint import pprint

def run():
    restaurant = Restaurant.objects.first()
    print (restaurant.name)
    restaurant.name = "New Delight"
    restaurant.save()
    # print(Rating.objects.filter(rating=3))
    pprint(connection.queries)