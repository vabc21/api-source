from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from fastapi.openapi.utils import get_openapi
from routes import departamentos_router, medicos_router, consultas_router
import logging

logging.basicConfig(
level=logging.INFO,
format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)
app = FastAPI(
title="Hospital API - Source",
description="API Fuente para sincronización de datos hospitalarios",
version="1.0.0"
)

# ===== CONFIGURACIÓN DE CORS =====
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)

#==== RUTAS =====
app.include_router(departamentos_router.router, prefix="/api", tags=["Departamentos"])
app.include_router(medicos_router.router, prefix="/api", tags=["Médicos"])
app.include_router(consultas_router.router, prefix="/api", tags=["Consultas"])

@app.get("/")
def read_root():
    """Endpoint raíz para verificar que la API está funcionando"""
    return {
    "mensaje": "API Fuente - Sistema de Gestión Hospitalaria",
    "versión": "1.0.0",
    "estado": "operativo",
    "documentación": "/docs"
}

# ===== EJECUTAR =====
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
    "main:app",
    host="0.0.0.0",
    port=8000,
    reload=True,
    log_level="info"
)