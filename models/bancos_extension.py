from odoo import models, fields

class BancosExtension(models.Model):
    _inherit = 'banco.datos'
    _description = 'Extension Banco Datos'

    observaciones = fields.Text(string='Observaciones')
    limite_credito = fields.Float(string='Límite de Crédito')
    cliente_vip = fields.Boolean(string='Cliente VIP')
    fecha_revision = fields.Date(string='Fecha de Revisión')
    color_cliente = fields.Selection([
        ('verde', 'Verde'),
        ('amarillo', 'Amarillo'),
        ('rojo', 'Rojo')
    ], string='Color del Cliente', default='verde')

    def accion_aprobar(self):
        for rec in self:
            rec.cliente_vip = True

    def accion_reiniciar(self):
        for rec in self:
            rec.cliente_vip = False
            rec.limite_credito = 0
            rec.observaciones = False