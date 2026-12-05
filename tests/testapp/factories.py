import wagtail_factories

from . import models


class PageWithColorFieldPageFactory(wagtail_factories.PageFactory):
    class Meta:
        model = models.PageWithColorField
