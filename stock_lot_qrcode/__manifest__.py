# Copyright © 2026 Oussama Ben Mahmoud
# License LGPL-3.0 (https://www.gnu.org/licenses/lgpl-3.0.html)
{
    'name': 'Lot/Série : QR code et certificat',
    'summary': 'QR code sur les étiquettes de lot/série, ouvrant le certificat PDF',
    'description': """
Étiquettes lot/série avec QR code, certificat PDF par lot et
numéros de lot sur la fiche produit.

© 2026 Oussama Ben Mahmoud
""",
    'version': '19.0.1.7.0',
    'category': 'Inventory/Inventory',
    'author': 'Oussama Ben Mahmoud',
    'maintainer': 'Oussama Ben Mahmoud',
    'license': 'LGPL-3',
    'depends': ['stock'],
    'data': ['views/stock_lot_views.xml', 'views/product_views.xml', 'report/lot_label_qr.xml'],
    'images': ['static/description/icon.png'],
    'installable': True,
}
