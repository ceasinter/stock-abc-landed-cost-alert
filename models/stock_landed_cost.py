from odoo import models, _

class StockLandedCost(models.Model):
    _inherit = 'stock.landed.cost'

    def button_validate(self):
        res = super().button_validate()
        for cost in self:
            cost._check_abc_landed_cost_variance()
        return res

    def _check_abc_landed_cost_variance(self):
        """Audita si el costo adicional aduanero/flete supera el umbral en productos Clase A."""
        activity_type = self.env.ref('mail.mail_activity_data_todo', raise_if_not_found=False)

        for line in self.valuation_adjustment_lines:
            product = line.product_id
            tmpl = product.product_tmpl_id

            if tmpl.abc_classification == 'a' and line.former_cost > 0:
                variance_pct = (line.additional_landed_cost / line.former_cost) * 100.0
                threshold = tmpl.landed_cost_alert_threshold or 10.0

                if variance_pct >= threshold:
                    message = _(
                        "⚠️ <b>ALERTA DE COSTO DE IMPORTACIÓN (Producto Clase A)</b><br/>"
                        "El documento de Costos en Destino <b>%s</b> incrementó el costo en un <b>%.2f%%</b> "
                        "(Umbral permitido: %.2f%%).<br/>"
                        "• Costo Anterior: %.2f<br/>"
                        "• Costo Adicional (Flete/Aduana): %.2f<br/>"
                        "<i>Se recomienda revisar márgenes y lista de precios de venta.</i>",
                        self.name,
                        variance_pct,
                        threshold,
                        line.former_cost,
                        line.additional_landed_cost,
                    )
                    tmpl.message_post(body=message, subtype_xmlid='mail.mt_comment')

                    if activity_type:
                        user_id = tmpl.responsible_id.id or self.env.user.id
                        self.env['mail.activity'].create({
                            'res_model_id': self.env['ir.model']._get_id('product.template'),
                            'res_id': tmpl.id,
                            'activity_type_id': activity_type.id,
                            'summary': _('Revisar margen de precio por alza en Costo Aduanero (+%.1f%%)') % variance_pct,
                            'note': message,
                            'user_id': user_id,
                        })
