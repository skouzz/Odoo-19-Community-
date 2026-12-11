# Copyright © 2026 Oussama Ben Mahmoud
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)
from odoo import http
from odoo.http import request
from odoo.tools import consteq


class LotCertificate(http.Controller):

    @http.route('/lot/certificate/<int:lot_id>/<string:token>', type='http', auth='public')
    def lot_certificate(self, lot_id, token):
        lot = request.env['stock.lot'].sudo().browse(lot_id).exists()
        if not lot or not lot.certificate or not consteq(token, lot._certificate_token()):
            return request.not_found()
        stream = request.env['ir.binary']._get_stream_from(
            lot, 'certificate',
            filename=lot.certificate_filename or 'certificat.pdf',
            mimetype='application/pdf',
        )
        return stream.get_response(as_attachment=False)
