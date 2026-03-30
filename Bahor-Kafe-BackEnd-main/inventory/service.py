# inventory/services.py
from .models import Recipe, StockMovement
from decimal import Decimal


def process_sale(product, qty, user):
    recipes = Recipe.objects.filter(product=product)

    for recipe in recipes:
        ingredient = recipe.ingredient
        needed = recipe.quantity * Decimal(qty)

        if ingredient.quantity < needed:
            raise ValueError(f"{ingredient.name} yetarli emas!")

        # minus qilish
        ingredient.quantity -= needed
        ingredient.save()

        # log yozish
        StockMovement.objects.create(
            ingredient=ingredient,
            type='SALE',
            quantity=needed,
            created_by=user
        )