from utils.database import execute_query_json
from models.departamento import DepartamentoCreate
import logging
import json
from typing import Dict, Any, Optional, List

logger = logging.getLogger(__name__)


class DepartamentosController:

    @staticmethod
    async def get_all(fecha_mayor: Optional[str] = None) -> Dict[str, Any]:
        try:
            logger.info("📋 GET: Obteniendo todos los departamentos")

            if fecha_mayor:
                logger.info(
                    f"   Aplicando filtro: fecha_creacion > {fecha_mayor}")
                query = """
                    SELECT id, nombre, ubicacion, fecha_creacion
                    FROM Departamentos
                    WHERE fecha_creacion > ?
                    ORDER BY fecha_creacion DESC
                """
                resultado_json = await execute_query_json(query, (fecha_mayor,))
            else:
                query = """
                    SELECT id, nombre, ubicacion, fecha_creacion
                    FROM Departamentos
                    ORDER BY id
                """
                resultado_json = await execute_query_json(query)

            resultados = json.loads(resultado_json)
            logger.info(f"✓ Encontrados {len(resultados)} departamentos")

            return {
                "exito": True,
                "codigo": 200,
                "mensaje": f"Se encontraron {len(resultados)} departamentos",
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
            logger.info(f"📋 GET: Obteniendo departamento {id}")

            query = """
                SELECT id, nombre, ubicacion, fecha_creacion
                FROM Departamentos
                WHERE id = ?
            """
            resultado_json = await execute_query_json(query, (id,))
            resultados = json.loads(resultado_json)

            if not resultados:
                return {
                    "exito": False,
                    "codigo": 404,
                    "mensaje": f"Departamento {id} no encontrado"
                }

            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Departamento encontrado",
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
    async def create(departamento: DepartamentoCreate) -> Dict[str, Any]:
        try:
            logger.info(f"➕ POST: Creando departamento: {departamento.nombre}")

            query = """
                INSERT INTO Departamentos (nombre, ubicacion, fecha_creacion)
                VALUES (?, ?, GETDATE())
            """
            await execute_query_json(
                query,
                (departamento.nombre, departamento.ubicacion),
                needs_commit=True
            )

            query_last = "SELECT @@IDENTITY AS id"
            resultado_json = await execute_query_json(query_last)
            resultado = json.loads(resultado_json)
            new_id = int(resultado[0]['id']) if resultado else None

            logger.info(f"✓ Departamento creado con ID: {new_id}")

            return {
                "exito": True,
                "codigo": 201,
                "mensaje": "Departamento creado exitosamente",
                "datos": {
                    "id": new_id,
                    "nombre": departamento.nombre,
                    "ubicacion": departamento.ubicacion
                }
            }
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            return {
                "exito": False,
                "codigo": 500,
                "mensaje": f"Error: {str(e)}"
            }

    @staticmethod
    async def update(id: int, departamento: DepartamentoCreate) -> Dict[str, Any]:
        try:
            logger.info(f"✏️  PUT: Actualizando departamento {id}")

            updates = []
            params = []

            if departamento.nombre:
                updates.append("nombre = ?")
                params.append(departamento.nombre)
            if departamento.ubicacion is not None:
                updates.append("ubicacion = ?")
                params.append(departamento.ubicacion)

            if not updates:
                return {
                    "exito": False,
                    "codigo": 400,
                    "mensaje": "No hay campos para actualizar"
                }

            params.append(id)
            query = f"UPDATE Departamentos SET {', '.join(updates)} WHERE id = ?"

            await execute_query_json(query, tuple(params), needs_commit=True)

            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Departamento actualizado exitosamente"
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
            logger.info(f"🗑️  DELETE: Eliminando departamento {id}")

            query = "DELETE FROM Departamentos WHERE id = ?"
            await execute_query_json(query, (id,), needs_commit=True)

            return {
                "exito": True,
                "codigo": 200,
                "mensaje": "Departamento eliminado exitosamente"
            }
        except Exception as e:
            logger.error(f"❌ Error: {str(e)}")
            return {
                "exito": False,
                "codigo": 500,
                "mensaje": f"Error: {str(e)}"
            }
