{
    'name': 'Linear Sale',
    'version': '1.0',
    'summary': 'Adds material_name to sale orders',
    'description': 'Inherit sale.order and add material_name field',
    'author': 'Generated',
    'category': 'Sales',
    'depends': ['sale'],
    'data': [
        'views/sale_order_views.xml',
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'application': False,
}
