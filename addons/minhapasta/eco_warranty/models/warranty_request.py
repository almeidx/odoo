from odoo import models, fields

class WarrantyRequest(models.Model):
    _name = 'eco.warranty.request'
    _description = 'Pedido de Garantia de Produto'
    name = fields.Char(string='Referência', required=True)
    request_date = fields.Date(string="Data do Pedido")
    product_id = fields.Many2one('product.product', string="Produto")
    customer_id = fields.Many2one('res.partner', string="Cliente")
