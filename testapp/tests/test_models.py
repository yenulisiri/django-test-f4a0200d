from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='add'
        )
        self.assertEqual(calculation.num1, 10.0)
        self.assertEqual(calculation.num2, 5.0)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, 15.0)

    def test_model_validation(self):
        with self.assertRaises(ValueError) as context:
            Calculation.objects.create(
                num1=10.0,
                num2=0.0,
                operation='divide'
            )

        self.assertEqual(str(context.exception), "Division by zero is not allowed.")

    def test_model_methods(self):
        calculation = Calculation.objects.create(
            num1=10.0,
            num2=5.0,
            operation='add'
        )
        self.assertEqual(str(calculation), '10.0 add 5.0 = 15.0')

        calculation = Calculation.objects.create(
            num1=20.0,
            num2=10.0,
            operation='subtract'
        )
        self.assertEqual(str(calculation), '20.0 subtract 10.0 = 10.0')

        calculation = Calculation.objects.create(
            num1=5.0,
            num2=3.0,
            operation='multiply'
        )
        self.assertEqual(str(calculation), '5.0 multiply 3.0 = 15.0')

        calculation = Calculation.objects.create(
            num1=15.0,
            num2=3.0,
            operation='divide'
        )
        self.assertEqual(str(calculation), '15.0 divide 3.0 = 5.0')