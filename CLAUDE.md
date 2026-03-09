# CLAUDE.md — Hub Armonía

## Qué es esto
Hub central de la agencia Armonía. Contiene instrucciones compartidas, agentes, procedimientos e integraciones que se conectan a cada proyecto cliente vía git submodule.

## Estructura

```
armonia/
├── agents/          # Directivas de agentes (prompts, roles)
├── procedures/      # SOPs y procedimientos estándar
├── schemas/         # Schemas compartidos (datos, APIs)
├── rules/           # Reglas de negocio y constitución
├── integrations/    # Integraciones reutilizables (Airtable, etc.)
├── skills/          # Skills/superpowers para Claude Code
├── templates/       # Templates para onboarding de clientes
└── VERSION          # Versión actual del hub
```

## Reglas Generales

1. Comunicación en español
2. Código limpio, sin over-engineering
3. Cada cliente tiene su propio CLAUDE.md con reglas específicas que tienen PRIORIDAD sobre este archivo
4. Las credenciales van en `.env` del cliente, NUNCA en el hub

## Cómo se usa

Este repo se agrega como submodule en `.armonia/` dentro de cada proyecto cliente:
```bash
git submodule add https://github.com/cuentamainagenciaIA/armonia.git .armonia
```

Claude Code lee este archivo cuando el CLAUDE.md del cliente lo referencia.
