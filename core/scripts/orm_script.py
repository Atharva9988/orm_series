from django.contrib.auth.models import User
from core.models import Restaurant, Rating, Sales
from django.utils import timezone
from django.db import connection

def run():
    print(Rating.objects.filter(rating__gte=5))
    # print(Rating.objects.filter(rating=3))
    print(connection.queries)