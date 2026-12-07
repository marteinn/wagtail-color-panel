import re

from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import TestCase

from wagtail_color_panel.blocks import NativeColorBlock
from wagtail_color_panel.widgets import ColorInputWidget


class ColorInputWidgetTest(TestCase):
    def test_referenced_static_files_exist(self):
        prefix = re.escape(settings.STATIC_URL + "wagtail_color_panel/")
        rendered_media = str(ColorInputWidget().media)

        paths = set(re.findall(rf'(?:src|href)="{prefix}([^"?]+)', rendered_media))

        self.assertIn("js/color-input-controller.js", paths)
        for path in paths:
            with self.subTest(path=path):
                self.assertIsNotNone(finders.find(f"wagtail_color_panel/{path}"))

    def test_block_widget_attaches_controller(self):
        html = NativeColorBlock().field.widget.render(
            "color", "#12AB34", attrs={"id": "id_color"}
        )

        self.assertIn('data-controller="color-input"', html)
        self.assertIn('data-color-input-target="text"', html)
        self.assertIn('data-color-input-target="picker"', html)

    def test_custom_data_action_is_kept(self):
        widget = ColorInputWidget(attrs={"data-action": "focus->custom#track"})

        attrs = widget.build_attrs(widget.attrs)

        self.assertEqual(
            attrs["data-action"],
            "focus->custom#track input->color-input#updatePicker",
        )
