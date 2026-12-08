from django.contrib.auth.models import User
from core.models import Restaurant, Rating, Sales
from django.utils import timezone
from django.db import connection

def run():
    restaurant = Restaurant.objects.first()
    print (restaurant.name)
    # print(Rating.objects.filter(rating=3))
    print(connection.queries)