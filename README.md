# Armonía — Hub Central

Hub central de la agencia Armonía. Contiene instrucciones compartidas, agentes, procedimientos e integraciones reutilizables.

## Arquitectura Hub-Spoke

```
armonia (hub)
├── Se conecta vía git submodule a cada cliente
├── Cada cliente controla cuándo actualiza
└── Vercel y otros deploys soportan submodules nativamente

CLIENTE/
├── .armonia/          ← submodule (link al hub)
├── CLAUDE.md          ← instrucciones del cliente (prioridad)
├── app/               ← código del cliente
└── .env.local         ← credenciales del cliente
```

## Uso

### Agregar a un cliente nuevo
```bash
cd /path/to/cliente
git submodule add https://github.com/cuentamainagenciaIA/armonia.git .armonia
cp .armonia/templates/client-CLAUDE.md.template CLAUDE.md
# Editar CLAUDE.md con reglas específicas del cliente
```

### Actualizar hub en un cliente
```bash
cd /path/to/cliente
git submodule update --remote .armonia
git add .armonia
git commit -m "chore: update armonia hub"
git push
```

## Clientes conectados
- [PRANARDI Medical](https://github.com/cuentamainagenciaIA/PRANARDI-medical) — Sistema de gestión médica

## Estructura
| Directorio | Contenido |
|------------|-----------|
| `agents/` | Directivas de agentes (prompts, roles) |
| `procedures/` | SOPs y procedimientos estándar |
| `schemas/` | Schemas compartidos |
| `rules/` | Reglas de negocio |
| `integrations/` | Integraciones reutilizables (Airtable, etc.) |
| `skills/` | Skills para Claude Code |
| `templates/` | Templates para onboarding |
