from django.contrib.auth.models import User
from core.models import Restaurant, Rating, Sale
from django.utils import timezone
from django.db import connection
from pprint import pprint

def run():
    Sale.objects.create(
        restaurant=Restaurant.objects.first(),
        income=1000.00,
        datetime=timezone.now()
    )

    Sale.objects.create(
            restaurant=Restaurant.objects.first(),
            income=4000.00,
            datetime=timezone.now()
        )

    Sale.objects.create(
            restaurant=Restaurant.objects.first(),
            income=8000.00,
            datetime=timezone.now()
        )