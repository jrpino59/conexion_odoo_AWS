import xmlrpc.client
from fastapi import APIRouter

router = APIRouter()

ODOO_URL = "https://pruebaerp.cl"
ODOO_DB  = "BD_prueba_03"
ODOO_USER = "jrpino59@gmail.com"
ODOO_API_KEY = "fec4be0cccfcf7c3f5abc5b56552b15c85940fab"

@router.get("/odoo/factura/{factura_id}")
def odoo_factura_detalle(factura_id: int):
    common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
    uid = common.authenticate(ODOO_DB, ODOO_USER, ODOO_API_KEY, {})
    models = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/object")

    factura = models.execute_kw(
        ODOO_DB, uid, ODOO_API_KEY,
        'account.move', 'read',
        [[factura_id]],
        {'fields': ['name', 'state', 'invoice_date', 'invoice_date_due',
                    'partner_id', 'amount_untaxed', 'amount_tax', 'amount_total',
                    'invoice_line_ids']}
    )[0]

    partner = models.execute_kw(
        ODOO_DB, uid, ODOO_API_KEY,
        'res.partner', 'read',
        [[factura['partner_id'][0]]],
        {'fields': ['vat', 'street', 'city']}
    )[0]

    lineas = models.execute_kw(
        ODOO_DB, uid, ODOO_API_KEY,
        'account.move.line', 'read',
        [factura['invoice_line_ids']],
        {'fields': ['name', 'quantity', 'price_unit', 'price_subtotal', 'tax_ids']}
    )

    return {
        "cabecera": {
            "numero":     factura['name'],
            "estado":     factura['state'],
            "fecha":      factura['invoice_date'],
            "fecha_venc": factura['invoice_date_due'],
            "cliente":    factura['partner_id'][1],
            "cliente_id": factura['partner_id'][0],
            "rut":        partner['vat'],
            "direccion":  partner['street'],
            "ciudad":     partner['city'],
            "neto":       factura['amount_untaxed'],
            "iva":        factura['amount_tax'],
            "total":      factura['amount_total'],
        },
        "lineas": [
            {
                "descripcion": l['name'],
                "cantidad":    l['quantity'],
                "precio_unit": l['price_unit'],
                "subtotal":    l['price_subtotal'],
            }
            for l in lineas
        ]
    }