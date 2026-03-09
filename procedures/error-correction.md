# Procedimiento de Corrección de Errores

Cuando se identifica un error cometido por Claude:

## 1. Parar
- No intentar arreglar rápido sin entender
- Identificar exactamente qué salió mal y por qué

## 2. Corregir
- Aplicar la corrección mínima necesaria
- No aprovechar para refactorizar o "mejorar" código alrededor

## 3. Documentar
- Agregar entrada en `CLAUDE.md → Lecciones Aprendidas`:
  ```
  - **[Fecha]** Descripción del error → Corrección aplicada
  ```

## 4. Prevenir
- Si el error puede repetirse, considerar:
  - Agregar regla a `rules/constitution.md`
  - Agregar check a `procedures/verification.md`
  - Agregar deny rule a `.claude/settings.json`

## 5. Verificar
- Ejecutar `procedures/verification.md` completo
- Confirmar que la corrección no introdujo nuevos problemas
