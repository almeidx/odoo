from odoo import models, fields

class WarrantyRequest(models.Model):
    _name = 'eco.warranty.request'
    _description = 'Pedido de Garantia de Produto'
    _order = 'request_date desc'

    # Identificação e datas
    name = fields.Char(string='Referência', required=True)
    request_date = fields.Date(string="Data do Pedido")
    purchase_date = fields.Date(string="Data de Compra")

    # Entidades
    customer_id = fields.Many2one('res.partner', string="Cliente", required=True)
    product_id = fields.Many2one('product.product', string="Produto", required=True)
    technician_id = fields.Many2one('res.users', string="Técnico Responsável")

    # Informação do pedido
    serial_no = fields.Char(string="Número de Série")
    issue_description = fields.Text(string="Descrição do Problema")
    resolution_notes = fields.Text(string="Notas da Resolução")

    # Estado e controlo
    warranty_status = fields.Selection([
        ('pending', 'Pendente'),
        ('under_review', 'Em Análise'),
        ('approved', 'Aprovado'),
        ('rejected', 'Rejeitado'),
        ('closed', 'Fechado'),
    ], string="Estado", default='pending')

    warranty_type = fields.Selection([
        ('manufacturer', 'Garantia do Fabricante'),
        ('vendor', 'Garantia do Fornecedor'),
    ], string="Tipo de Garantia")

    repair_location = fields.Selection([
        ('onsite', 'No Local'),
        ('workshop', 'Oficina'),
    ], string="Local de Reparação")

    # Datas e anexos
    resolution_date = fields.Date(string="Data de Conclusão")
    attachment_ids = fields.Many2many('ir.attachment', string="Anexos")

    # Estado interno
    active = fields.Boolean(string="Ativo", default=True)
