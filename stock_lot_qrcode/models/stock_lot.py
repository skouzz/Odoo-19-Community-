# Copyright © 2026 Oussama Ben Mahmoud
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)
import base64

from odoo import api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import hmac


class StockLot(models.Model):
    _inherit = 'stock.lot'

    certificate = fields.Binary(string='Certificat (PDF)', attachment=True, copy=False)
    certificate_filename = fields.Char(copy=False)

    @api.constrains('certificate')
    def _check_certificate(self):
        for lot in self:
            if lot.certificate and not base64.b64decode(lot.certificate).startswith(b'%PDF'):
                raise ValidationError("Le certificat doit être un fichier PDF.")

    def _certificate_token(self):
        self.ensure_one()
        return hmac(self.env(su=True), 'stock-lot-certificate', self.id)[:20]

    def _get_qr_value(self):
        """Contenu du QR code : lien du certificat, sinon numéro de lot."""
        self.ensure_one()
        if not self.certificate:
            return self.name
        return f'{self.get_base_url()}/lot/certificate/{self.id}/{self._certificate_token()}'

    product_tmpl_id = fields.Many2one(related='product_id.product_tmpl_id', store=True, index=True)


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    lot_ids = fields.One2many('stock.lot', 'product_tmpl_id', string='Numéros de lot/série',
                              groups='stock.group_stock_user')
    lot_number = fields.Char(
        string='Numéro de lot', compute='_compute_lot_number',
        search='_search_lot_number', groups='stock.group_stock_user')

    @api.depends('lot_ids.name', 'lot_ids.quant_ids.quantity')
    def _compute_lot_number(self):
        for product in self:
            lots = product.lot_ids.filtered(lambda lot: lot.product_qty > 0)
            product.lot_number = ', '.join(lots.mapped('name')) or False

    def _search_lot_number(self, operator, value):
        if operator not in ('=', 'in', 'like', 'ilike'):
            return NotImplemented
        lots = self.env['stock.lot'].search([('name', operator, value), ('product_qty', '>', 0)])
        return [('id', 'in', lots.product_tmpl_id.ids)]
