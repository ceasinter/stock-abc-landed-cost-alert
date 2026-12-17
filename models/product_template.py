from datetime import timedelta
from odoo import api, fields, models, _

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    abc_classification = fields.Selection(
        [
            ('a', 'Clase A (Alta Rotación - 80%)'),
            ('b', 'Clase B (Rotación Media - 15%)'),
            ('c', 'Clase C (Baja Rotación - 5%)'),
            ('none', 'Sin Movimiento'),
        ],
        string='Clasificación ABC',
        default='none',
        tracking=True,
        help='Clasificación basada en el volumen de salidas de inventario de los últimos 90 días.',
    )
    abc_last_qty_out = fields.Float(
        string='Salidas Últimos 90 Días',
        readonly=True,
    )
    landed_cost_alert_threshold = fields.Float(
        string='Umbral Alerta Costo Importación (%)',
        default=10.0,
        help='Porcentaje máximo de incremento permitido en Costos en Destino antes de generar alerta.',
    )

    def action_recompute_abc_single(self):
        """Permite recalcular manualmente la rotación desde la ficha del producto."""
        self.cron_recompute_abc_classification()

    @api.model
    def cron_recompute_abc_classification(self):
        """Calcula Pareto (80/15/5) sobre unidades despachadas en los últimos 90 días."""
        date_limit = fields.Datetime.now() - timedelta(days=90)
        products = self.search([('type', '=', 'consu'), ('is_storable', '=', True)])
        if not products:
            products = self.search([('type', '!=', 'service')])

        product_volumes = []
        total_global_qty = 0.0

        for tmpl in products:
            moves = self.env['stock.move'].search([
                ('product_id.product_tmpl_id', '=', tmpl.id),
                ('state', '=', 'done'),
                ('location_dest_id.usage', '=', 'customer'),
                ('date', '>=', date_limit),
            ])
            qty_out = sum(moves.mapped('product_uom_qty'))
            tmpl.abc_last_qty_out = qty_out
            if qty_out > 0:
                product_volumes.append((tmpl, qty_out))
                total_global_qty += qty_out
            else:
                tmpl.abc_classification = 'none'

        if total_global_qty <= 0:
            return

        # Ordenar de mayor a menor volumen de salida
        product_volumes.sort(key=lambda x: x[1], reverse=True)
        accumulated_qty = 0.0

        for tmpl, qty in product_volumes:
            accumulated_qty += qty
            ratio = (accumulated_qty / total_global_qty) * 100.0
            if ratio <= 80.0:
                tmpl.abc_classification = 'a'
            elif ratio <= 95.0:
                tmpl.abc_classification = 'b'
            else:
                tmpl.abc_classification = 'c'
