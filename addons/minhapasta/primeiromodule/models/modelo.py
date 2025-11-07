from odoo import fields, models

class TestModel(models.Model):
    _name = "teste_modelo"
    _description = "Teste de modelo"
    nome = fields.Char()
