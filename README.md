# API Odoo 18 CE - Integración Bsale

## Descripción
Middleware desarrollado en FastAPI que conecta Odoo 18 CE con Bsale
para la emisión de Documentos Tributarios Electrónicos (DTE) en Chile.

## Arquitectura
Odoo 18 CE → FastAPI → Bsale → SII → respuesta de vuelta a Odoo

## Tecnologías
- Python 3.13
- FastAPI
- Uvicorn
- XML-RPC (protocolo nativo de Odoo)

## Estructura del proyecto
API_ODOO/
├── main.py              # Punto de entrada — une todos los routers
├── conexion_odoo.py     # Endpoints de conexión y autenticación con Odoo
├── lista_facturas.py    # Endpoint de listado de facturas
├── detalle_factura.py   # Endpoint de detalle de una factura
├── requirements.txt     # Dependencias del proyecto
└── README.md            # Documentación

## Instalación

1. Clonar el repositorio
git clone <url-del-repositorio>
cd API_ODOO

2. Crear entorno virtual
python -m venv venv

3. Activar entorno virtual
.\venv\Scripts\Activate.ps1

4. Instalar dependencias
pip install -r requirements.txt

5. Arrancar el servidor
uvicorn main:app --reload

6. Abrir Swagger UI
http://127.0.0.1:8000/docs

## Endpoints

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /odoo/version | Versión del servidor Odoo |
| GET | /odoo/ping | Autenticación y conexión con Odoo |
| GET | /odoo/facturas | Lista las últimas 5 facturas confirmadas |
| GET | /odoo/factura/{id} | Detalle completo de una factura por ID |

## Infraestructura Odoo
| Dato | Valor |
|---|---|
| Proveedor | AWS Lightsail |
| Dominio | https://pruebaerp.cl |
| Versión | Odoo 18 CE |
| Instalación | Docker / docker-compose |
| Base de datos | BD_prueba_03 |

## Fases del proyecto

### FASE 1 — Conexión FastAPI ↔ Odoo ✅
- [x] Verificar API XML-RPC activa en Odoo
- [x] Crear usuario técnico en Odoo
- [x] Generar API Key
- [x] Proyecto FastAPI estructurado con routers
- [x] Autenticación exitosa FastAPI → Odoo
- [x] Listado de facturas confirmadas
- [x] Detalle completo de factura con RUT, dirección y líneas

### FASE 2 — Conexión FastAPI ↔ Bsale ⏳
- [ ] Credenciales Bsale
- [ ] Mapeo campos Odoo → Bsale
- [ ] Envío de factura a Bsale
- [ ] Recepción DTE desde Bsale
- [ ] Escritura de vuelta en Odoo

## Notas importantes
- xmlrpc viene incluido en Python 3, no requiere instalación separada
- El nombre de la BD es sensible a mayúsculas: BD_prueba_03
- Las credenciales no deben subirse a repositorios públicos