# Checklist: Onboarding de Cliente Nuevo

## Pre-setup
- [ ] Repo del cliente creado en GitHub
- [ ] Deploy configurado (Vercel/otro)
- [ ] Credenciales en `.env.local` del cliente
- [ ] Acceso al dashboard del cliente (Supabase, etc.)

## Conexión al hub
- [ ] `git submodule add https://github.com/cuentamainagenciaIA/armonia.git .armonia`
- [ ] Copiar template: `cp .armonia/templates/client-CLAUDE.md.template CLAUDE.md`
- [ ] Editar CLAUDE.md con reglas específicas del cliente
- [ ] Commit y push
- [ ] Verificar que el deploy funciona con el submodule

## Post-setup
- [ ] Agregar cliente a la lista en `armonia/README.md`
- [ ] Configurar agentes si aplica (Relevance AI, etc.)
- [ ] Documentar credenciales en lugar seguro (fuera de git)
