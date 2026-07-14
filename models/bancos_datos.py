from odoo import models, fields, api

class BancoDatos(models.Model):
    _name = 'banco.datos'
    _description = 'Datos del Banco'

    id_cliente = fields.Char(string='ID del Cliente', required=True, copy=False, store=True)

    name = fields.Char(string='Nombre del Banco', required=True)
    usuario= fields.Many2one('res.users', string='Usuario Responsable', required=True)
    correo =fields.Char(string='Correo Electrónico',related='usuario.login', readonly=True)
    telefono = fields.Char(string='Teléfono')
    website = fields.Char(string='Sitio Web')
    estado = fields.Selection([('deudor', 'Deudor'), ('no_deudor', 'No Deudor')], string='Estado del Cliente', default='no_deudor', required=True)
    prioridad = fields.Selection([('ninguna', 'Ninguna'), 
                                  ('baja', 'Baja'),
                                    ('media', 'Media'),
                                    ('alta', 'Alta')], string='Prioridad del Cliente', default='ninguna', required=True)
    
    multas_relacionadas=fields.Many2one('banco.multas',string='Multas Relacionadas')
    
    def accion_marcar_como_deudor(self):
        for rec in self:
            rec.estado = 'deudor'
            rec.prioridad = 'media'
    def accion_marcar_como_no_deudor(self):
        for rec in self:
            rec.estado = 'no_deudor'
            rec.prioridad = 'ninguna'


    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('id_cliente', 'Nuevo') == 'Nuevo':
                vals['id_cliente'] = self.env['ir.sequence'].next_by_code(
                    'banco.datos'
                ) or 'Nuevo'
        return super().create(vals_list)
    
