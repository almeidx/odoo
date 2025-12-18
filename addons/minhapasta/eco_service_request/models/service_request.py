from odoo import models, fields, api

class ServiceRequest(models.Model):
    _name = 'eco.service.request'
    _description = 'Pedido de Assistência Técnica / Instalação'
    _order = 'request_date desc'

    # -----------------------------
    # IDENTIFICAÇÃO
    # -----------------------------
    name = fields.Char(string='Referência do Pedido', required=True)
    request_date = fields.Date(string="Data do Pedido", default=fields.Date.context_today)
    scheduled_date = fields.Datetime(string="Data Agendada")
    completion_date = fields.Datetime(string="Data de Conclusão")

    # -----------------------------
    # TIPO E DETALHES DO SERVIÇO
    # -----------------------------
    service_type = fields.Selection([
        ('installation', 'Instalação'),
        ('maintenance', 'Manutenção'),
        ('repair', 'Assistência Técnica'),
    ], string="Tipo de Serviço", required=True)

    priority = fields.Selection([
        ('low', 'Baixa'),
        ('normal', 'Normal'),
        ('high', 'Alta'),
        ('urgent', 'Urgente'),
    ], string="Prioridade", default='normal')

    description = fields.Text(string="Descrição do Pedido")
    resolution_notes = fields.Text(string="Notas da Intervenção / Conclusão")

    # -----------------------------
    # ENTIDADES ENVOLVIDAS
    # -----------------------------
    customer_id = fields.Many2one('res.partner', string="Cliente", required=True)
    technician_id = fields.Many2one('hr.employee', string="Técnico Responsável")
    company_id = fields.Many2one('res.company', string="Empresa", default=lambda self: self.env.company)

    # -----------------------------
    # LOCALIZAÇÃO E CONTACTOS
    # -----------------------------
    address = fields.Char(string="Local de Intervenção")
    contact_phone = fields.Char(string="Telefone de Contacto")

    # -----------------------------
    # ESTADO DO PEDIDO
    # -----------------------------
    state = fields.Selection([
        ('draft', 'Rascunho'),
        ('scheduled', 'Agendado'),
        ('in_progress', 'Em Execução'),
        ('done', 'Concluído'),
        ('cancelled', 'Cancelado'),
    ], string='Estado', default='draft')

    # -----------------------------
    # CUSTOS E ANEXOS
    # -----------------------------
    service_cost = fields.Float(string="Custo do Serviço (€)")
    parts_cost = fields.Float(string="Custo das Peças (€)")
    total_cost = fields.Float(string="Custo Total (€)", compute="_compute_total_cost", store=True)
    attachment_ids = fields.Many2many('ir.attachment', string="Anexos Relacionados")

    # -----------------------------
    # ADMINISTRATIVO
    # -----------------------------
    internal_notes = fields.Text(string="Notas Internas")
    active = fields.Boolean(string="Ativo", default=True)

    # -----------------------------
    # CÁLCULOS AUTOMÁTICOS
    # -----------------------------
    @api.depends('service_cost', 'parts_cost')
    def _compute_total_cost(self):
        for record in self:
            record.total_cost = (record.service_cost or 0.0) + (record.parts_cost or 0.0)
