# /ship — Formatear, commit y PR

Ejecuta el flujo completo de entrega:

1. Revisar `git status` y `git diff` para entender los cambios
2. Verificar que no haya archivos sensibles (.env, credenciales) en staging
3. Crear commit semántico siguiendo convención:
   - `feat:` nueva funcionalidad
   - `fix:` corrección de bug
   - `docs:` documentación
   - `refactor:` reestructuración sin cambio funcional
   - `chore:` mantenimiento
4. Push a la rama actual
5. Crear PR con `gh pr create`:
   - Título corto (<70 chars)
   - Body con ## Summary y ## Test plan
6. Mostrar URL del PR al usuario

IMPORTANTE: Pedir confirmación del mensaje de commit antes de ejecutar.
