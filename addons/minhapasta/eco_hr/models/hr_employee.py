from odoo import models, fields

class HrEmployee(models.Model):
    _inherit = 'hr.employee'
    technician_type = fields.Selection([
        ('installation', 'Técnico de Instalação'),
        ('maintenance', 'Técnico de Manutenção'),
        ('internal', 'Técnico Interno'),
    ], string="Tipo de Técnico")
