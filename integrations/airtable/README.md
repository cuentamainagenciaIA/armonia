# Integración Airtable

Módulo para gestionar la interacción con Airtable como base de datos central.
Permite registrar interacciones, costos y logs de agentes.

## Setup

```bash
pip install -r requirements.txt
```

## Variables de entorno requeridas

```
AIRTABLE_API_KEY=pat...
AIRTABLE_BASE_ID=app...
```

## Tablas esperadas en Airtable

| Tabla | Campos |
|-------|--------|
| `Interactions` | SessionID, User, Message, Type, Cost |
| `AgentLogs` | AgentName, Action, Details, Status |
| `Costs` | Date, Model, TotalTokens, TotalCost |

## Uso

```python
from integrations.airtable.airtable_manager import AirtableManager

manager = AirtableManager()
manager.log_interaction("session-1", "user", "Hola", "User")
manager.log_agent_action("Orquestador", "Lectura", "archivo.py", "Success")
manager.log_daily_cost("gpt-4o", 1500, 0.03)
```
