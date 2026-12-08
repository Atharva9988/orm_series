from django.contrib.auth.models import User
from core.models import Restaurant, Rating, Sales
from django.utils import timezone
from django.db import connection

def run():
    restaurants = Restaurant.objects.first()
    user = User.objects.first()

    Rating.objects.create(user=user, restaurant=restaurants, rating=5)