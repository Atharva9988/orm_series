from core.models import Restaurant, Rating, Sales
from django.utils import timezone

def run():

    restaurant = Restaurant()
    restaurant.name = 'My Sweet Restaurant'
    restaurant.latitude = 40.7128
    restaurant.longitude = -74.0060
    restaurant.date_opened = timezone.now()
    restaurant.restaurant_type = Restaurant.TypeChoices.INDIAN
    restaurant.save()