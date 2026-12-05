from typing import Any

from wagtail.admin.panels import FieldPanel

from wagtail_color_panel.widgets import ColorInputWidget


class NativeColorPanel(FieldPanel):
    def get_form_options(self) -> dict[str, Any]:
        opts = super().get_form_options()
        opts["widgets"] = {
            self.field_name: ColorInputWidget(),
        }
        return opts
