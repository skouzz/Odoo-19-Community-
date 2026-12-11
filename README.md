# Lot/Série : QR code et certificat — Odoo 19

QR codes on lot/serial number labels, linked to each lot's PDF certificate.

*Étiquettes de lot/série avec QR code ouvrant le certificat PDF du lot.*

**Author:** Oussama Ben Mahmoud © 2026 · **License:** LGPL-3 · **Odoo:** 19.0

## Features

- **QR code** on lot/serial labels, in PDF and ZPL formats
- **PDF certificate** attached to each lot or serial number
- Scanning the QR code **opens the certificate**; without a certificate, it contains the lot/serial number
- PDF labels show the product name and the lot/serial number
- On the product form (for Inventory users):
  - a **Numéro de lot** field listing only the numbers with stock on hand
  - a **Numéros de lot/série** tab to create and edit numbers and certificates
- Product search by lot number in stock

The module's own labels and messages are in French.

## Installation

1. Clone this repository:
   ```bash
   git clone -b 19.0 <repository-url>
   ```
2. Add the folder **containing** `stock_lot_qrcode` to `addons_path` in `odoo.conf`.
3. Restart Odoo.
4. Enable developer mode, then go to **Apps → Update Apps List**.
5. Search for `stock_lot_qrcode` and click **Install**.

> Do not use **Import Module**: it does not run the module's Python code.

To upgrade: pull the new version, restart Odoo, then click **Upgrade** on the module.

## Configuration

1. **Inventory → Configuration → Settings**: enable **Lots & Serial Numbers**.
2. Keep **GS1 barcodes for lots/serial numbers** disabled, otherwise the standard DataMatrix is printed.
3. **Settings → Technical → System Parameters**:
   - set `web.base.url` to an address reachable by the people scanning, for example `https://erp.example.com`
   - set `web.base.url.freeze` to `True`

## Usage

1. On a product, enable tracking **by lot** or **by unique serial number**.
2. Open a lot, upload the file in **Certificat (PDF)** and save.
3. Print with **Print → Lot/Serial Number (PDF)** or **(ZPL)**.
4. Scan the label.

| Format | Printer | Notes |
|---|---|---|
| PDF | Office or label printer | A4 sheet of 4 × 12 labels |
| ZPL | Zebra / ZPL compatible | Downloaded as `.txt`; send it raw to the printer |

## Security

**Anyone who has the QR code link can read the certificate, without logging in.**
Do not attach confidential information. Links are signed, so they cannot be guessed from the lot ID.

## Limitations

- Printed QR codes keep the address used at print time. If it changes, reprint the labels.
- On a lot with a certificate, a barcode scanner reads the link, not the lot number.
- Long product names are cut on the small PDF label.
- On a server with several databases, configure `dbfilter` so public links reach the right one.
- ZPL output has not been tested on a physical printer.

## License

[LGPL-3.0](stock_lot_qrcode/LICENSE) — © 2026 Oussama Ben Mahmoud
