# /onboard-client — Conectar cliente nuevo al hub

Automatiza el onboarding de un proyecto cliente:

1. Preguntar al usuario:
   - Nombre del repo (ej: `PRANARDI-medical`)
   - URL del repo en GitHub
   - Stack principal (ej: Vercel + Supabase)

2. En el repo del cliente, ejecutar:
   ```bash
   git submodule add https://github.com/cuentamainagenciaIA/armonia.git .armonia
   ```

3. Crear `CLAUDE.md` en el repo cliente usando el template de `templates/client-claude-md.md`

4. Registrar el cliente en la memoria de Armonía (MEMORY.md → Clientes conectados)

5. Confirmar al usuario:
   - Submodule conectado
   - CLAUDE.md creado
   - Cliente registrado

IMPORTANTE: No ejecutar sin confirmación del usuario en cada paso.
