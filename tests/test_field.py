from django.core.exceptions import ValidationError
from django.test import TestCase

from tests.testapp.factories import PageWithColorFieldPageFactory


class FieldTest(TestCase):
    def test_invalid_color_hash_value_raises_error(self):
        with self.assertRaises(ValidationError) as ctx:
            PageWithColorFieldPageFactory.create(color="#0G0000")
        self.assertTrue("Enter a valid color hash" in str(ctx.exception))

    def test_valid_value_is_saved(self):
        page = PageWithColorFieldPageFactory.create(color="#FF0000")
        page.refresh_from_db()
        self.assertEqual(page.color, "#FF0000")
