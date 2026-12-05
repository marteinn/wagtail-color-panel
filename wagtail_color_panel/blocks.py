from collections.abc import Callable, Iterable
from typing import Any

from django import forms
from django.utils.functional import cached_property
from wagtail.blocks import FieldBlock

from wagtail_color_panel.validators import hex_triplet_validator
from wagtail_color_panel.widgets import ColorInputWidget


class NativeColorBlock(FieldBlock):
    def __init__(
        self,
        required: bool = True,  # noqa: FBT001, FBT002
        help_text: str | None = None,
        validators: Iterable[Callable[[str], None]] = (),
        **kwargs: Any,
    ) -> None:
        self.field_options = {
            "required": required,
            "help_text": help_text,
            "max_length": 7,
            "min_length": 7,
            "validators": [hex_triplet_validator, *validators],
        }
        super().__init__(**kwargs)

    @cached_property
    def field(self) -> forms.CharField:
        field_kwargs = {"widget": ColorInputWidget()}
        field_kwargs.update(self.field_options)
        return forms.CharField(**field_kwargs)

    class Meta:
        icon = "radio-full"
