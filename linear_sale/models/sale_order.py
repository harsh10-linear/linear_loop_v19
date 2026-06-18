from odoo import models, fields


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    material_name = fields.Char(string='Material Name')
