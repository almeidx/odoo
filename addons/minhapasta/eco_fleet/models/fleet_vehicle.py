from odoo import models, fields

class FleetVehicle(models.Model):
    _inherit = 'fleet.vehicle'
    technician_id = fields.Many2one('hr.employee', string="Técnico Responsável")
