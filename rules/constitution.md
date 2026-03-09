# Constitución Armonía — Reglas de Negocio

## Convenciones de nombres
- Repos de clientes: `NOMBRE-proyecto` (ej: `PRANARDI-medical`)
- Branches: `feat/`, `fix/`, `docs/`, `chore/` + descripción corta en kebab-case
- Commits: convención semántica (`feat:`, `fix:`, `docs:`, `refactor:`, `chore:`)

## Credenciales y seguridad
- Credenciales SIEMPRE en `.env` del cliente, NUNCA en el hub
- Archivos `.env` NUNCA se commitean (verificar `.gitignore`)
- API keys se rotan cada 90 días mínimo

## Política de errores
- Todo error corregido se documenta en `CLAUDE.md → Lecciones Aprendidas`
- Antes de declarar algo "listo", verificar con el procedimiento `procedures/verification.md`
- Si un error se repite, escalar a regla permanente en este archivo

## Comunicación
- Idioma: español
- Explicaciones: honestas, objetivas, sin adornos
- Ante la duda: preguntar, no asumir

## Despliegue
- Preferir ejecución en servidor (no depender de computadora local)
- Cada cliente define su propio stack en su CLAUDE.md
