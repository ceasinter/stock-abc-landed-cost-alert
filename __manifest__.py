# -*- coding: utf-8 -*-
{
    "name": "Inventory ABC Classification & Landed Cost Variance Alert",
    "version": "1.0",
    "category": "Inventory/Inventory",
    "summary": "Clasificación ABC automática y alertas de variación de costos aduaneros en destino",
    "description": """
        Clasifica los productos en categorías A, B y C según su rotación de salidas
        en los últimos 90 días y audita los Costos en Destino (stock_landed_costs)
        alertando desviaciones críticas en productos de alta rotación (Clase A).
    """,
    "author": 'Carlos Amaro',
    "depends": ["base", 'stock', 'stock_landed_costs', 'mail'],
    "data": [
    # "security/ir.model.access.csv",
    "data/ir.cron.data.xml",
    "views/product_template_views.xml"
    ],
    "assets": {},
    "license": "LGPL-3",
    "installable": True,
    "auto_install": False,
    "application": True
}