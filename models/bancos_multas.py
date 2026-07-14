from odoo import models, fields, api
from odoo.exceptions import ValidationError

class BancoMultas(models.Model):
    _name='banco.multas'
    _description='Multas de Banco predefinidas'

    name=fields.Char(string='Objetivo de la Multa', required=True)
    fecha_de_plazo=fields.Date(string='Fecha de Inicio', required=True,default=fields.Date.today)
    fecha_de_fin_plazo=fields.Date(string='Fecha de Fin', required=True,default=fields.Date.today)
    multa_inicial=fields.Float(string='Monto de la Multa Inicial', required=True)
    incremento_multa=fields.Float(string='Incremento de la Multa por dia', required=True)
    dias_permitidos=fields.Integer(string='Dias antes de aumentar la multa')
    deudores_ids=fields.Many2many('banco.datos',string='Deudores Asociados',domain=[('estado','=','deudor')])
    campo_prueba=fields.One2many('banco.datos','multas_relacionadas',string='campo de prueba')
    multa_total=fields.Float(string='Multa total', compute = '_compute_multa_total', store=True)


    @api.constrains('fecha_de_plazo','fecha_de_fin_plazo')
    def _check_fechas(self):
        for rec in self:  
            if rec.fecha_de_plazo > rec.fecha_de_fin_plazo:
                raise ValidationError('La fecha de fin no puede ser menor a la de emisión')
            
    @api.depends('fecha_de_plazo','fecha_de_fin_plazo','dias_permitidos','multa_inicial','incremento_multa')
    def _compute_multa_total(self):
        for rec in self:
            resultado = rec.fecha_de_fin_plazo - rec.fecha_de_plazo
            if rec.dias_permitidos > resultado.days:
                rec.multa_total=rec.multa_inicial
            else:
                rec.multa_total=rec.multa_inicial + (rec.incremento_multa * resultado.days)




