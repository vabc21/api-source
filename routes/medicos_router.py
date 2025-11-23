from fastapi import APIRouter, Query
from controllers.medicos_controller import MedicosController
from models import MedicoCreate, MedicoResponse
from typing import Optional
import logging

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/medicos", response_model=dict)
async def get_medicos(fecha_mayor: Optional[str] = Query(None)):
    """GET /api/medicos"""
    return await MedicosController.get_all(fecha_mayor)


@router.get("/medicos/{id}", response_model=dict)
async def get_medico(id: int):
    """GET /api/medicos/{id}"""
    return await MedicosController.get_by_id(id)


@router.post("/medicos", status_code=201, response_model=dict)
async def create_medico(medico: MedicoCreate):
    """POST /api/medicos"""
    return await MedicosController.create(medico)


@router.put("/medicos/{id}", response_model=dict)
async def update_medico(id: int, medico: MedicoCreate):
    """PUT /api/medicos/{id}"""
    return await MedicosController.update(id, medico)


@router.delete("/medicos/{id}", response_model=dict)
async def delete_medico(id: int):
    """DELETE /api/medicos/{id}"""
    return await MedicosController.delete(id)
