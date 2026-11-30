from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    tour_schedule_revision = fields.Integer(default=0, readonly=True, copy=False)
