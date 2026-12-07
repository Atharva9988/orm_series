from core.models import Restaurant, Rating, Sales
from django.utils import timezone
from django.db import connection

def run():

    restaurant = Restaurant.objects.first()[0]
    print(restaurant)

    print(connection.queries)
    