import xmlrpc.client
from fastapi import FastAPI

app = FastAPI()

# Datos de conexión a Odoo
ODOO_URL = "https://pruebaerp.cl"
ODOO_DB  = "BD_prueba_03"
ODOO_USER = "jrpino59@gmail.com"
ODOO_API_KEY = "fec4be0cccfcf7c3f5abc5b56552b15c85940fab"

@app.get("/")
def inicio():
    return {"mensaje": "FastAPI funcionando correctamente"}

@app.get("/odoo/version")
def odoo_version():
    common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
    version = common.version()
    return {"odoo_version": version}

@app.get("/odoo/ping")
def odoo_ping():
    common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
    uid = common.authenticate(ODOO_DB, ODOO_USER, ODOO_API_KEY, {})
    if uid:
        return {"estado": "conexión exitosa", "uid": uid}
    else:
        return {"estado": "error", "mensaje": "No se pudo autenticar"}

@app.get("/odoo/facturas")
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