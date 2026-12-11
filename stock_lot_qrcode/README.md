# Lot/Série : QR code et certificat (Odoo 19)

© 2026 Oussama Ben Mahmoud. Licence LGPL-3.

## Fonctions
- QR code sur les étiquettes PDF et ZPL des lots et numéros de série
- Certificat PDF par lot, ouvert en scannant le QR code
- Numéros de lot en stock et onglet de gestion sur la fiche produit

## Installation
Copier le dossier `stock_lot_qrcode` dans un dossier de l'`addons_path`, redémarrer
Odoo, mettre à jour la liste des applications puis installer.
L'option « Importer un module » ne convient pas (le module contient du Python).

## Configuration
- Activer les numéros de lot et de série dans les paramètres de l'Inventaire.
- Régler `web.base.url` sur une adresse accessible depuis les téléphones.
- Laisser les codes-barres GS1 désactivés pour les lots.

## Important
Toute personne ayant le lien du QR code peut lire le certificat, sans connexion.
Ne pas y mettre d'informations confidentielles.
