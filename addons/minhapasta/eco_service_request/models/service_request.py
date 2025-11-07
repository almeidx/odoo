from odoo import models, fields

class ServiceRequest(models.Model):
    _name = 'eco.service.request'
    _description = 'Pedido de Assistência Técnica / Instalação'

    name = fields.Char(string='Referência do Pedido', required=True)

    service_type = fields.Selection([
        ('installation', 'Instalação'), # 
        ('maintenance', 'Manutenção'),  # [cite: 156]
        ('repair', 'Assistência Técnica'), # 
    ], string="Tipo de Serviço")
    
    customer_id = fields.Many2one('res.partner', string="Cliente")
    technician_id = fields.Many2one('hr.employee', string="Técnico")
    
    state = fields.Selection([
        ('draft', 'Rascunho'),
        ('scheduled', 'Agendado'),
        ('done', 'Concluído'),
    ], string='Estado', default='draft')
