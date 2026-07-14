{
    'name': 'Banco prestamos y otros',
    'version': '1.0',
    'summary': 'Practica de Odoo',
    'author': 'Marcos Mena',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'data/data_secuencia.xml',
        'views/banco_datos.xml',
        'views/bancos_multas.xml',
        'views/banco_extension.xml'
    ],

    'category': 'Sales',
    'license': 'LGPL-3',
    'application': True,
    'installable': True,
}