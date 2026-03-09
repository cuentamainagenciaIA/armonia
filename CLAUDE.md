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

## Regla #0 — Solo con aprobación explícita

**NUNCA escribir, crear o modificar archivos en el proyecto sin aprobación explícita del usuario.** Esto incluye:
- No crear archivos "por si acaso" o porque parece buena idea
- No agregar código, configs, docs o cualquier cosa que no haya sido pedida y confirmada
- Las conversaciones, ideas y borradores NO son aprobación — solo cuenta un "sí" claro
- Ante la duda, preguntar antes de escribir

Esta regla aplica a todos los repos (hub y clientes).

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

## Regla #1 — Documentar errores corregidos

Cuando Claude cometa un error y sea corregido:
1. Identificar la causa raíz (no solo el síntoma)
2. Aplicar la corrección
3. Agregar la lección a la sección "Lecciones Aprendidas" de este archivo
4. Verificar que no haya otros lugares con el mismo error

Esto evita repetir los mismos errores entre sesiones.

## Lecciones Aprendidas

<!-- Agregar aquí errores corregidos en formato: -->
<!-- - **[Fecha]** Descripción del error → Corrección aplicada -->

(Vacío por ahora — se llena orgánicamente conforme se trabaja)

## Comandos Disponibles

Slash commands en `.claude/commands/`:

| Comando | Descripción |
|---|---|
| `/ship` | Formatear, commit semántico y crear PR |
| `/onboard-client` | Conectar cliente nuevo al hub |

Para invocar: `/nombre` en cualquier sesión de Claude Code.
