from utils.database import execute_query_json
from models.consulta import ConsultaCreate
import logging
import json
from typing import Dict, Any, Optional

logger = logging.getLogger(__name__)


class ConsultasController:

    @staticmethod
    async def get_all(fecha_mayor: Optional[str] = None) -> Dict[str, Any]:
        try:
            logger.info("📋 GET: Obteniendo todas las consultas")

            if fecha_mayor:
                query = """
                    SELECT id, medico_id, nombre_paciente, diagnostico, fecha_consulta
                    FROM Consultas
                    WHERE fecha_consulta > ?
                    ORDER BY fecha_consulta DESC
                """
                resultado_json = await execute_query_json(query, (fecha_mayor,))
            else:
                query = """
                    SELECT id, medico_id, nombre_paciente, diagnostico, fecha_consulta
                    FROM Consultas
                    ORDER BY id
                """
                resultado_json = await execute_query_json(query)

            resultados = json.loads(resultado_json)
            return {
                "exito": True,
                "codigo": 200,
                "mensaje": f"Se encontraron {len(resultados)} consultas",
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
            logger.info(f"📋 GET: Obteniendo consulta {id}")

            query = """
                SELECT id, medico_id, nombre_paciente, diagnostico, fecha_consulta
                FROM Consultas
                WHERE id = ?
            """
            resultado_json = await execute_query_json(query, (id,))
            resultados = json.loads(resultado_json)

            if not resultados:
                return {
                    "exito": False,
                    "codigo": 404,
                    "mensaje": f"Consulta {id} no encontrada"
                }

            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Consulta encontrada",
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
    async def create(consulta: ConsultaCreate) -> Dict[str, Any]:
        try:
            logger.info(
                f"➕ POST: Creando consulta para: {consulta.nombre_paciente}")

            query = """
                INSERT INTO Consultas (medico_id, nombre_paciente, diagnostico, fecha_consulta)
                VALUES (?, ?, ?, GETDATE())
            """
            await execute_query_json(
                query,
                (consulta.medico_id, consulta.nombre_paciente, consulta.diagnostico),
                needs_commit=True
            )

            query_last = "SELECT @@IDENTITY AS id"
            resultado_json = await execute_query_json(query_last)
            resultado = json.loads(resultado_json)
            new_id = int(resultado[0]['id']) if resultado else None

            return {
                "exito": True,
                "codigo": 201,
                "mensaje": "Consulta creada exitosamente",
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
    async def update(id: int, consulta: ConsultaCreate) -> Dict[str, Any]:
        try:
            logger.info(f"✏️  PUT: Actualizando consulta {id}")

            updates = []
            params = []

            if consulta.medico_id:
                updates.append("medico_id = ?")
                params.append(consulta.medico_id)
            if consulta.nombre_paciente:
                updates.append("nombre_paciente = ?")
                params.append(consulta.nombre_paciente)
            if consulta.diagnostico is not None:
                updates.append("diagnostico = ?")
                params.append(consulta.diagnostico)

            if not updates:
                return {
                    "exito": False,
                    "codigo": 400,
                    "mensaje": "No hay campos para actualizar"
                }

            params.append(id)
            query = f"UPDATE Consultas SET {', '.join(updates)} WHERE id = ?"

            await execute_query_json(query, tuple(params), needs_commit=True)

            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Consulta actualizada exitosamente"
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
            logger.info(f"🗑️  DELETE: Eliminando consulta {id}")

            query = "DELETE FROM Consultas WHERE id = ?"
            await execute_query_json(query, (id,), needs_commit=True)

            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Consulta eliminada exitosamente"
            }
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            return {
                "exito": False,
                "codigo": 500,
                "mensaje": f"Error: {str(e)}"
            }
