from utils.database import execute_query_json
from models.medico import MedicoCreate
import logging
import json
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)

class MedicosController:
    
    @staticmethod
    async def get_all(fecha_mayor: Optional[str] = None) -> Dict[str, Any]:
        try:
            logger.info("📋 GET: Obteniendo todos los médicos")
            
            if fecha_mayor:
                logger.info(f"   Filtrando por fecha_registro > {fecha_mayor}")
                query = """
                    SELECT id, departamento_id, nombre, apellido, especialidad, fecha_registro
                    FROM Medicos
                    WHERE fecha_registro > ?
                    ORDER BY fecha_registro DESC
                """
                resultado_json = await execute_query_json(query, (fecha_mayor,))
            else:
                query = """
                    SELECT id, departamento_id, nombre, apellido, especialidad, fecha_registro
                    FROM Medicos
                    ORDER BY id
                """
                resultado_json = await execute_query_json(query)
            
            resultados = json.loads(resultado_json)
            return {
                "exito": True,
                "codigo": 200,
                "mensaje": f"Se encontraron {len(resultados)} médicos",
                "datos": resultados
            }
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            return {
                "exito": False,
                "codigo": 500,
                "mensaje": f"Error: {str(e)}"
            }
    
    @staticmethod
    async def get_by_id(id: int) -> Dict[str, Any]:
        try:
            logger.info(f"📋 GET: Obteniendo médico {id}")
            
            query = """
                SELECT id, departamento_id, nombre, apellido, especialidad, fecha_registro
                FROM Medicos
                WHERE id = ?
            """
            resultado_json = await execute_query_json(query, (id,))
            resultados = json.loads(resultado_json)
            
            if not resultados:
                return {
                    "exito": False,
                    "codigo": 404,
                    "mensaje": f"Médico {id} no encontrado"
                }
            
            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Médico encontrado",
                "datos": resultados[0]
            }
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            return {
                "exito": False,
                "codigo": 500,
                "mensaje": f"Error: {str(e)}"
            }
    
    @staticmethod
    async def create(medico: MedicoCreate) -> Dict[str, Any]:
        try:
            logger.info(f"➕ POST: Creando médico: {medico.nombre} {medico.apellido}")
            
            query = """
                INSERT INTO Medicos (departamento_id, nombre, apellido, especialidad, fecha_registro)
                VALUES (?, ?, ?, ?, GETDATE())
            """
            await execute_query_json(
                query, 
                (medico.departamento_id, medico.nombre, medico.apellido, medico.especialidad), 
                needs_commit=True
            )
            
            query_last = "SELECT @@IDENTITY AS id"
            resultado_json = await execute_query_json(query_last)
            resultado = json.loads(resultado_json)
            new_id = int(resultado[0]['id']) if resultado else None
            
            return {
                "exito": True,
                "codigo": 201,
                "mensaje": "Médico creado exitosamente",
                "datos": {"id": new_id}
            }
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            return {
                "exito": False,
                "codigo": 500,
                "mensaje": f"Error: {str(e)}"
            }
    
    @staticmethod
    async def update(id: int, medico: MedicoCreate) -> Dict[str, Any]:
        try:
            logger.info(f"✏️  PUT: Actualizando médico {id}")
            
            updates = []
            params = []
            
            if medico.departamento_id:
                updates.append("departamento_id = ?")
                params.append(medico.departamento_id)
            if medico.nombre:
                updates.append("nombre = ?")
                params.append(medico.nombre)
            if medico.apellido:
                updates.append("apellido = ?")
                params.append(medico.apellido)
            if medico.especialidad is not None:
                updates.append("especialidad = ?")
                params.append(medico.especialidad)
            
            if not updates:
                return {
                    "exito": False,
                    "codigo": 400,
                    "mensaje": "No hay campos para actualizar"
                }
            
            params.append(id)
            query = f"UPDATE Medicos SET {', '.join(updates)} WHERE id = ?"
            
            await execute_query_json(query, tuple(params), needs_commit=True)
            
            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Médico actualizado exitosamente"
            }
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            return {
                "exito": False,
                "codigo": 500,
                "mensaje": f"Error: {str(e)}"
            }
    
    @staticmethod
    async def delete(id: int) -> Dict[str, Any]:
        try:
            logger.info(f"🗑️  DELETE: Eliminando médico {id}")
            
            query = "DELETE FROM Medicos WHERE id = ?"
            await execute_query_json(query, (id,), needs_commit=True)
            
            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Médico eliminado exitosamente"
            }
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            return {
                "exito": False,
                "codigo": 500,
                "mensaje": f"Error: {str(e)}"
            }