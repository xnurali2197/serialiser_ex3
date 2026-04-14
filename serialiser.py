from rest_framework.exceptions import ValidationError

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

    def update(self, instance, validated_data):
        new_price = validated_data.get('price', instance.price)

        if instance.price:
            diff = abs(new_price - instance.price) / instance.price
            if diff > 0.5:
                raise ValidationError("Price change too large")

        return super().update(instance, validated_data)
