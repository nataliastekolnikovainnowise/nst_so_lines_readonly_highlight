# -*- coding: utf-8 -*-
{
    'name': 'SO Lines Readonly Highlight',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Highlight readonly fields in Sale Order lines',
    'description': """
        Highlights readonly fields in Sale Order lines with gray background
    """,
    'author': 'NATALIA STEKOLNIKOVA',
    'depends': ['sale'],
    'data': [],
    'assets': {
        'web.assets_backend': [
            'nst_so_lines_readonly_highlight/static/src/scss/so_lines_readonly.scss',
        ],
    },
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
