from rest_framework import serializers
from .models import Ingredient, Recipe,Dish


class IngredientSerializer(serializers.ModelSerializer):
    status = serializers.SerializerMethodField()
    unit_name = serializers.CharField(source="unit.name", read_only=True)

    class Meta:
        model = Ingredient
        fields = [
            "id",
            "name",
            "quantity",
            "min_quantity",
            "unit_name",
            "status",
            "branch"
        ]

    def get_status(self, obj):
        if obj.quantity <= obj.min_quantity:
            return {
                "type": "LOW",
                "label": "⚠️ Past qoldiq"
            }
        return {
            "type": "OK",
            "label": "OK"
        }

class RecipeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recipe
        fields = "__all__"


class DishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dish
        fields = "__all__"