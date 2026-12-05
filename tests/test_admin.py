from django.test import TestCase
from django.urls import reverse
from wagtail.models import Page
from wagtail.test.utils import WagtailTestUtils

from tests.testapp.models import (
    PageWithColorField,
    PageWithPolyfillColorField,
    PageWithStreamfield,
)
from wagtail_color_panel.edit_handlers import PolyfillColorPanel


class AdminTestCase(TestCase, WagtailTestUtils):
    def setUp(self):
        self.login()
        self.root = Page.objects.get(depth=1)

    def add_url(self, model):
        return reverse(
            "wagtailadmin_pages:add",
            args=("testapp", model._meta.model_name, self.root.pk),
        )


class ColorPanelAdminTest(AdminTestCase):
    def test_create_view_renders_color_widget(self):
        response = self.client.get(self.add_url(PageWithColorField))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'data-controller="color-input"')
        self.assertContains(response, 'id="id_color-color"')
        self.assertNotContains(response, 'value="None"')
        self.assertContains(
            response, "wagtail_color_panel/js/color-input-controller.js"
        )

    def test_edit_view_renders_saved_color(self):
        page = self.root.add_child(
            instance=PageWithColorField(title="Color", slug="color", color="#12AB34")
        )

        response = self.client.get(reverse("wagtailadmin_pages:edit", args=(page.pk,)))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="id_color-color"')
        self.assertContains(response, 'value="#12AB34"', count=2)

    def test_valid_color_is_saved(self):
        response = self.client.post(
            self.add_url(PageWithColorField),
            {"title": "Color", "slug": "color", "color": "#12AB34"},
        )

        self.assertEqual(response.status_code, 302)
        page = PageWithColorField.objects.get(slug="color")
        self.assertEqual(page.color, "#12AB34")

    def test_invalid_color_is_rejected(self):
        response = self.client.post(
            self.add_url(PageWithColorField),
            {"title": "Color", "slug": "color", "color": "#12AB3G"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter a valid color hash")
        self.assertFalse(PageWithColorField.objects.filter(slug="color").exists())


class ColorBlockAdminTest(AdminTestCase):
    def test_edit_view_includes_color_block_definition(self):
        page = self.root.add_child(
            instance=PageWithStreamfield(
                title="Stream", slug="stream", body=[("color", "#12AB34")]
            )
        )

        response = self.client.get(reverse("wagtailadmin_pages:edit", args=(page.pk,)))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "wagtail_color_panel.widgets.ColorInput")
        self.assertContains(
            response, "wagtail_color_panel/js/color-input-widget-telepath.js"
        )
        self.assertContains(response, "#12AB34")


class PolyfillColorPanelAdminTest(AdminTestCase):
    def test_panel_is_deprecated(self):
        with self.assertWarns(DeprecationWarning):
            PolyfillColorPanel("color")

    def test_create_view_renders_polyfill_widget(self):
        response = self.client.get(self.add_url(PageWithPolyfillColorField))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "spectrum.min.js")
        self.assertContains(response, '$("#" + "id_color")')
