from core.models import Restaurant, Rating, Sales
from django.utils import timezone
from django.db import connection

def run():
    print(Restaurant.objects.all())

    # print(connection.queries)
    