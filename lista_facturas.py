import xmlrpc.client
from fastapi import APIRouter

router = APIRouter()

ODOO_URL = "https://pruebaerp.cl"
ODOO_DB  = "BD_prueba_03"
ODOO_USER = "jrpino59@gmail.com"
ODOO_API_KEY = "fec4be0cccfcf7c3f5abc5b56552b15c85940fab"

@router.get("/odoo/facturas")
def odoo_facturas():
    common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
    uid = common.authenticate(ODOO_DB, ODOO_USER, ODOO_API_KEY, {})
    models = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/object")
    facturas = models.execute_kw(
        ODOO_DB, uid, ODOO_API_KEY,
        'account.move', 'search_read',
        [[['move_type', '=', 'out_invoice'], ['state', '=', 'posted']]],
        {'fields': ['name', 'partner_id', 'amount_total', 'state', 'invoice_date'], 'limit': 5}
    )
    return {"total": len(facturas), "facturas": facturas}