import re

from django.conf import settings
from django.contrib.staticfiles import finders
from django.test import TestCase
from wagtail.admin.telepath import JSContext

from wagtail_color_panel.widgets import ColorInputWidget


class ColorInputWidgetTest(TestCase):
    def test_referenced_static_files_exist(self):
        widget = ColorInputWidget()
        telepath_context = JSContext()
        telepath_context.pack(widget)
        prefix = re.escape(settings.STATIC_URL + "wagtail_color_panel/")
        rendered_media = str(widget.media + telepath_context.media)

        paths = set(re.findall(rf'(?:src|href)="{prefix}([^"?]+)', rendered_media))

        self.assertIn("js/color-input-widget-telepath.js", paths)
        for path in paths:
            with self.subTest(path=path):
                self.assertIsNotNone(finders.find(f"wagtail_color_panel/{path}"))
