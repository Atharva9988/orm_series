from django.contrib.auth.models import User
from core.models import Restaurant, Rating, Sale
from django.utils import timezone
from django.db import connection
from pprint import pprint

def run():
    restaurant = Restaurant.objects.all()
    restaurant.update(
        date_opened=timezone.now(),
    )

    print(connection.queries)