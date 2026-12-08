from core.models import Restaurant, Rating, Sales
from django.utils import timezone
from django.db import connection

def run():
    Restaurant.objects.create(
        name = "Frost Delight",
        date_opened = timezone.now(),
        restaurant_type = Restaurant.TypeChoices.DESSERT,
    )

    print(connection.queries)
    