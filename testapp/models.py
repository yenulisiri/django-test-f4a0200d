from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

class Calculation(models.Model):
    num1 = models.FloatField()
    num2 = models.FloatField()
    operation = models.CharField(max_length=20, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division')
    ])
    result = models.FloatField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.num1} {self.operation} {self.num2} = {self.result}'

    def save(self, *args, **kwargs):
        if self.operation == 'add':
            self.result = self.num1 + self.num2
        elif self.operation == 'subtract':
            self.result = self.num1 - self.num2
        elif self.operation == 'multiply':
            self.result = self.num1 * self.num2
        elif self.operation == 'divide':
            if self.num2 == 0:
                raise ValueError("Division by zero is not allowed.")
            self.result = self.num1 / self.num2
        super().save(*args, **kwargs)