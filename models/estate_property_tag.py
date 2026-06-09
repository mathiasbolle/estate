from odoo import fields
from odoo.orm import models


class EstatePropertyTag(models.Model):
    _name = "estate.property.tag"

    name = fields.Char(required=True)
