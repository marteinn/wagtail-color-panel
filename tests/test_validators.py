from django.core.exceptions import ValidationError
from django.test import SimpleTestCase

from wagtail_color_panel.validators import hex_triplet_validator


class HexTripletValidatorTest(SimpleTestCase):
    def test_accepts_six_digit_hex_in_any_case(self):
        for value in ["#000000", "#ffffff", "#FFFFFF", "#a1B2c3"]:
            with self.subTest(value=value):
                hex_triplet_validator(value)

    def test_rejects_non_triplet_values(self):
        for value in [
            "",
            "#fff",
            "#ff0000aa",
            "ff0000",
            "#ff00 0",
            " #ff0000",
            "#ff0000\n",
            "rgb(255,0,0)",
        ]:
            with self.subTest(value=value):
                with self.assertRaises(ValidationError):
                    hex_triplet_validator(value)
