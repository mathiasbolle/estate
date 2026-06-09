from dateutil.relativedelta import relativedelta
from odoo import fields
from odoo.fields import Date
from odoo.models import Model


class EstateProperty(Model):
    _name = "estate.property"
    _description = "An estate property."

    def _three_months_after_today(self):
        return Date.today() + relativedelta(months=3)

    name = fields.Char(string="Title")
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date(
        copy=False, default=_three_months_after_today, string="Available From"
    )
    expected_price = fields.Float()
    selling_price = fields.Float(copy=False, readonly=True)
    bedrooms = fields.Integer(default=2)
    living_area = fields.Integer(string="Living Area (sqm)")
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    active = fields.Boolean(default=True)  # Reserved Fields such as state
    state = fields.Selection(
        required=True,
        copy=False,
        default="NEW",
        selection=[
            ("NEW", "New"),
            ("OFFER RECEIVED", "Offer Received"),
            ("OFFER ACCEPTED", "Offer Accepted"),
            ("SOLD", "Sold"),
            ("CANCELLED", "Cancelled"),
        ],
    )
    garden_area = fields.Integer()
    garden_orientation = fields.Selection(
        selection=[
            ("NORTH", "North"),
            ("SOUTH", "South"),
            ("EAST", "East"),
            ("WEST", "West"),
        ]
    )
    property_type_id = fields.Many2one("estate.property.type", string="Property type")
    # buyer is res.partner
    partner_id = fields.Many2one("res.partner", copy=False, string="Buyer")
    user_id = fields.Many2one(
        "res.users", default=lambda self: self.env.user, string="Salesman"
    )
    # salesperson res.user
    tag_ids = fields.Many2many("estate.property.tag")
    offer_ids = fields.One2many("estate.property.offer", "property_id")
