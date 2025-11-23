from fastapi import APIRouter, Query
from controllers.consultas_controller import ConsultasController
from models import ConsultaCreate, ConsultaResponse
from typing import Optional
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/consultas", response_model=dict)
async def get_consultas(fecha_mayor: Optional[str] = Query(None)):
    """GET /api/consultas"""
    return await ConsultasController.get_all(fecha_mayor)


@router.get("/consultas/{id}", response_model=dict)
async def get_consulta(id: int):
    """GET /api/consultas/{id}"""
    return await ConsultasController.get_by_id(id)


@router.post("/consultas", status_code=201, response_model=dict)
async def create_consulta(consulta: ConsultaCreate):
    """POST /api/consultas"""
    return await ConsultasController.create(consulta)


@router.put("/consultas/{id}", response_model=dict)
async def update_consulta(id: int, consulta: ConsultaCreate):
    """PUT /api/consultas/{id}"""
    return await ConsultasController.update(id, consulta)


@router.delete("/consultas/{id}", response_model=dict)
async def delete_consulta(id: int):
    """DELETE /api/consultas/{id}"""
    return await ConsultasController.delete(id)
