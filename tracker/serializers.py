from rest_framework import serializers
from .models import Category, Transaction

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "type"]

class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = [
            "id",
            "amount",
            "category",
            "description",
            "date",
            "created_at",
        ]
        read_only_fields = ["created_at"]

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError("Amount must be greater than 0")
        return value


    def validate_category(self, category):
        request = self.context.get("request")

        # Проверка: категория принадлежит пользователю
        if category.owner != request.user:
            raise serializers.ValidationError("Чужая категория недоступна")

        return category

    def create(self, validated_data):
        request = self.context.get("request")
        category = validated_data["category"]

        # Автоматически ставим owner и type
        validated_data["owner"] = request.user
        validated_data["type"] = category.type

        return super().create(validated_data)

    def update(self, instance, validated_data):
        # Если меняют категорию — обновляем type
        category = validated_data.get("category", instance.category)

        validated_data["type"] = category.type

        return super().update(instance, validated_data)
