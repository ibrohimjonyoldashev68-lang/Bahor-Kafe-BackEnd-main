from rest_framework.viewsets import ModelViewSet
from .models import Ingredient, Recipe, Dish
from .serializer import IngredientSerializer, RecipeSerializer, DishSerializer


class IngredientViewSet(ModelViewSet):
    queryset = Ingredient.objects.filter(is_active=True)
    serializer_class = IngredientSerializer



class RecipeViewSet(ModelViewSet):
    queryset = Recipe.objects.all()
    serializer_class = RecipeSerializer


class DishViewSet(ModelViewSet):
    queryset = Dish.objects.all()
    serializer_class = DishSerializer