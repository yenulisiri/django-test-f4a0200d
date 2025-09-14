from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = '__all__'

    def validate(self, data):
        if data['operation'] == 'divide' and data['num2'] == 0:
            raise serializers.ValidationError("Division by zero is not allowed.")
        return data