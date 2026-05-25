import xmlrpc.client
from fastapi import APIRouter

router = APIRouter()

ODOO_URL = "https://pruebaerp.cl"
ODOO_DB  = "BD_prueba_03"
ODOO_USER = "jrpino59@gmail.com"
ODOO_API_KEY = "fec4be0cccfcf7c3f5abc5b56552b15c85940fab"

@router.get("/odoo/version")
def odoo_version():
    common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
    version = common.version()
    return {"odoo_version": version}

@router.get("/odoo/ping")
def odoo_ping():
    common = xmlrpc.client.ServerProxy(f"{ODOO_URL}/xmlrpc/2/common")
    uid = common.authenticate(ODOO_DB, ODOO_USER, ODOO_API_KEY, {})
    if uid:
        return {"estado": "conexión exitosa", "uid": uid}
    else:
        return {"estado": "error", "mensaje": "No se pudo autenticar"}