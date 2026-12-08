from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """A QUICK MARKET user: a buyer, a seller, or both.

    For now this is identical to Django's built-in user. Having our own
    model from the start lets us add phone-number login and mobile money
    payout details later without rebuilding the database.
    """
