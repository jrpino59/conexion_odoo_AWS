from fastapi import FastAPI
from conexion_odoo import router as conexion_router
from lista_facturas import router as facturas_router
from detalle_factura import router as detalle_router

app = FastAPI(title="API Odoo 18 CE - Integración Bsale")

app.include_router(conexion_router)
app.include_router(facturas_router)
app.include_router(detalle_router)