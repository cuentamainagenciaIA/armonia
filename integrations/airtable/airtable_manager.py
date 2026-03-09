"""
Airtable Manager
================
Módulo para gestionar la interacción con Airtable como base de datos central.
Permite registrar interacciones, costos y logs de agentes.
"""

import os
import logging
from datetime import datetime
from typing import Optional, Dict, Any, List
from pyairtable import Api
from pyairtable.formulas import match

# Configurar logger
logger = logging.getLogger(__name__)

class AirtableManager:
    def __init__(self, api_key: Optional[str] = None, base_id: Optional[str] = None):
        """
        Inicializa el gestor de Airtable.
        Si no se proveen credenciales, intenta leerlas de las variables de entorno.
        """
        self.api_key = api_key or os.getenv("AIRTABLE_API_KEY")
        self.base_id = base_id or os.getenv("AIRTABLE_BASE_ID")
        self.api = None
        self.base = None
        
        if not self.api_key or not self.base_id:
            logger.warning("⚠️ Credenciales de Airtable no encontradas. El modo base de datos está desactivado.")
            return

        try:
            self.api = Api(self.api_key)
            self.table_interactions = self.api.table(self.base_id, "Interactions")
            self.table_logs = self.api.table(self.base_id, "AgentLogs")
            self.table_costs = self.api.table(self.base_id, "Costs")
            logger.info("✅ Conexión a Airtable establecida correctamente.")
        except Exception as e:
            logger.error(f"❌ Error al conectar con Airtable: {e}")
            self.api = None

    def is_connected(self) -> bool:
        """Devuelve True si la conexión a Airtable está activa."""
        return self.api is not None

    def log_interaction(self, session_id: str, user: str, message: str, type_: str, cost: float = 0.0) -> Optional[Dict]:
        """
        Registra una interacción (mensaje de usuario o respuesta de IA).
        
        Args:
            session_id (str): ID único de la sesión de chat.
            user (str): Identificador del usuario o "System"/"Assistant".
            message (str): El contenido del mensaje.
            type_ (str): "User", "AI", o "System".
            cost (float): Costo estimado de esta interacción (si aplica).
            
        Returns:
            Dict: El registro creado o None si falló.
        """
        if not self.is_connected():
            return None

        try:
            record = self.table_interactions.create({
                "SessionID": session_id,
                "User": user,
                "Message": message,
                "Type": type_,
                "Cost": cost,
                # Timestamp es automático en Airtable (Created Time)
            })
            return record
        except Exception as e:
            logger.error(f"Error al registrar interacción en Airtable: {e}")
            return None

    def log_agent_action(self, agent_name: str, action: str, details: str, status: str = "Success") -> Optional[Dict]:
        """
        Registra una acción interna de un agente.
        
        Args:
            agent_name (str): Nombre del agente (ej: "Orquestador").
            action (str): Acción realizada (ej: "Lectura de archivo").
            details (str): Detalles técnicos o resultado.
            status (str): "Success", "Error", "Pending".
        """
        if not self.is_connected():
            return None

        try:
            record = self.table_logs.create({
                "AgentName": agent_name,
                "Action": action,
                "Details": str(details),
                "Status": status
            })
            return record
        except Exception as e:
            logger.error(f"Error al registrar log de agente en Airtable: {e}")
            return None

    def log_daily_cost(self, model: str, tokens: int, cost: float) -> Optional[Dict]:
        """
        Registra o actualiza el costo diario para un modelo específico.
        Intenta buscar un registro existente para el día de hoy y el modelo, y lo actualiza.
        Si no existe, crea uno nuevo.
        """
        if not self.is_connected():
            return None

        today_str = datetime.now().strftime("%Y-%m-%d")
        
        try:
            # Buscar si ya existe un registro para hoy y este modelo
            # Nota: Esto requiere que la columna Date sea de tipo Date o Text que coincida
            formula = match({"Date": today_str, "Model": model})
            existing_records = self.table_costs.all(formula=formula)

            if existing_records:
                # Actualizar existente (sumar valores)
                record_id = existing_records[0]['id']
                current_tokens = existing_records[0]['fields'].get('TotalTokens', 0)
                current_cost = existing_records[0]['fields'].get('TotalCost', 0)
                
                return self.table_costs.update(record_id, {
                    "TotalTokens": current_tokens + tokens,
                    "TotalCost": current_cost + cost
                })
            else:
                # Crear nuevo
                return self.table_costs.create({
                    "Date": today_str,
                    "Model": model,
                    "TotalTokens": tokens,
                    "TotalCost": cost
                })
        except Exception as e:
            logger.error(f"Error al registrar costos en Airtable: {e}")
            return None

# Instancia global para uso sencillo
airtable = AirtableManager()
