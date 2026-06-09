from odoo import fields
from odoo.orm import models


class EstatePropertyOffer(models.Model):
    _name = "estate.property.offer"

    price = fields.Float()
    status = fields.Selection(
        selection=[("ACCEPTED", "Accepted"), ("REFUSED", "Refused")], copy=False
    )
    partner_id = fields.Many2one("res.partner", required=True)
    property_id = fields.Many2one("estate.property", required=True)
