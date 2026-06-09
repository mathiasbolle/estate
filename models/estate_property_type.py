from odoo import fields
from odoo.models import Model


class EstatePropertyType(Model):
    _name = "estate.property.type"

    name = fields.Char(required=True)
