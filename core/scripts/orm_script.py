from core.models import Restaurant, Rating, Sales
from django.utils import timezone
from django.db import connection

def run():

    restaurants = Restaurant.objects.all()
    # print(restaurants)

    print(restaurants.query)