from fastapi import APIRouter, Query
from controllers.departamentos_controller import DepartamentosController
from typing import Optional
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/departamentos")
async def get_departamentos(fecha_mayor: Optional[str] = Query(None)):
    """GET /api/departamentos - Obtiene todos los departamentos"""
    logger.info("GET /api/departamentos")
    return await DepartamentosController.get_all(fecha_mayor)


@router.get("/departamentos/{id}")
async def get_departamento(id: int):
    """GET /api/departamentos/{id} - Obtiene un departamento específico"""
    logger.info("GET /api/departamentos/{id}")
    return await DepartamentosController.get_by_id(id)


@router.post("/departamentos", status_code=201)
async def create_departamento(nombre: str, ubicacion: Optional[str] = None):
    """POST /api/departamentos - Crea un nuevo departamento"""
    logger.info("POST /api/departamentos")
    return await DepartamentosController.create(nombre, ubicacion)


@router.put("/departamentos/{id}")
async def update_departamento(id: int, nombre: Optional[str] = None, ubicacion: Optional[str] = None):
    """PUT /api/departamentos/{id} - Actualiza un departamento"""
    logger.info("PUT /api/departamentos/{id}")
    return await DepartamentosController.update(id, nombre, ubicacion)


@router.delete("/departamentos/{id}")
async def delete_departamento(id: int):
    """DELETE /api/departamentos/{id} - Elimina un departamento"""
    logger.info("DELETE /api/departamentos/{id}")
    return await DepartamentosController.delete(id)
