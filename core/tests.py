from django.test import TestCase
from .models import generate_reference_code


class CoreUtilsTestCase(TestCase):
    def test_generate_reference_code_format(self):
        code = generate_reference_code("HB")
        parts = code.split("-")
        self.assertEqual(len(parts), 3)
        self.assertEqual(parts[0], "HB")
        self.assertEqual(len(parts[2]), 4)
        self.assertTrue(parts[2].isdigit())

