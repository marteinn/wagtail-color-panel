from typing import Any

from django.forms import Media, widgets
from wagtail.admin.telepath import register
from wagtail.admin.telepath.widgets import WidgetAdapter


class ColorInputWidget(widgets.TextInput):
    template_name = "wagtail_color_panel/widgets/color-input-widget.html"

    def __init__(self, attrs: dict[str, Any] | None = None) -> None:
        default_attrs = {
            "class": "color-input-widget__text-input",
        }
        attrs = attrs or {}
        attrs = {**default_attrs, **attrs}
        super().__init__(attrs=attrs)

    def build_attrs(self, *args: Any, **kwargs: Any) -> dict[str, Any]:
        attrs = super().build_attrs(*args, **kwargs)
        attrs["data-controller"] = "color-input"
        return attrs

    @property
    def media(self) -> Media:
        return Media(
            css={
                "all": [
                    "wagtail_color_panel/css/color-input-widget.css",
                ]
            },
            js=[
                "wagtail_color_panel/js/color-input-widget.js",
                "wagtail_color_panel/js/color-input-controller.js",
            ],
        )


class ColorInputWidgetAdapter(WidgetAdapter):
    js_constructor = "wagtail_color_panel.widgets.ColorInput"

    class Media:
        js = [
            "wagtail_color_panel/js/color-input-widget-telepath.js",
        ]


register(ColorInputWidgetAdapter(), ColorInputWidget)
