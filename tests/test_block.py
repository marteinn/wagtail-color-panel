from django.core.exceptions import ValidationError
from django.test import TestCase

from wagtail_color_panel.blocks import NativeColorBlock


def reject_black(value):
    if value.upper() == "#000000":
        message = "Black is not allowed"
        raise ValidationError(message)


class BlockTest(TestCase):
    def test_that_hex_colors_are_validated(self):
        block = NativeColorBlock()
        with self.assertRaises(ValidationError) as ctx:
            block.clean("Invalid")

        self.assertTrue("Enter a valid color hash" in str(ctx.exception))

    def test_optional_block_accepts_empty_value(self):
        self.assertEqual(NativeColorBlock(required=False).clean(""), "")

    def test_custom_validators_run_alongside_hex_validation(self):
        block = NativeColorBlock(validators=[reject_black])

        with self.assertRaisesMessage(ValidationError, "Black is not allowed"):
            block.clean("#000000")
        with self.assertRaisesMessage(ValidationError, "Enter a valid color hash"):
            block.clean("#GGGGGG")
        self.assertEqual(block.clean("#FFFFFF"), "#FFFFFF")
