# -*- coding: utf-8 -*-
{
    'name': "Ai Resume Recommender",

    'summary': """
        Starting module for "resume recommedation using ai"
    """,

    'description': """
        Starting module for "resume recommendation using ai and recommeding to  hr"
    """,

    'author': "Odoo",
    'website': "https://www.odoo.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'hr',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base', 'web','hr_recruitment'],
    'application': True,
    'installable': True,
    'data': [
        'views/inherit_recruitment.xml',


    ],

    'license': 'AGPL-3'
}
