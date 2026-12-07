from typing import Any

from django.forms import Media, widgets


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
        attrs["data-color-input-target"] = "text"
        attrs["data-action"] = " ".join(
            filter(None, [attrs.get("data-action"), "input->color-input#updatePicker"])
        )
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
                "wagtail_color_panel/js/color-input-controller.js",
            ],
        )
