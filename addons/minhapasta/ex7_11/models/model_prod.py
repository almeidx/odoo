from odoo import fields, models
class ProdutoAgricola(models.Model):
    _name = "ex7_11.produto_agricola"
    _description = "Produtos agrícolas"
    designacao = fields.Char(string="Designação", required=True)
    preco = fields.Float(string="Preço", default=0.0)
