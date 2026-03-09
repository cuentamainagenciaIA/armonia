# Procedimiento de Verificación

Antes de declarar cualquier tarea como "lista", ejecutar estos checks:

## 1. ¿El código funciona?
- Si hay tests, correrlos
- Si no hay tests, verificar manualmente el flujo principal
- Si es config/docs, verificar sintaxis (JSON válido, markdown renderiza bien)

## 2. ¿Se rompió algo existente?
- `git diff` para revisar todos los cambios
- Verificar que no se eliminó código que se usa en otro lugar
- Verificar imports/referencias rotas

## 3. ¿Cumple con las reglas?
- Revisar `rules/constitution.md` (convenciones, seguridad)
- Revisar `CLAUDE.md` del proyecto (reglas específicas)
- No hay archivos `.env` o credenciales expuestas

## 4. ¿Está limpio?
- No hay código comentado sin razón
- No hay archivos temporales o de debug
- `git status` muestra solo los cambios esperados
