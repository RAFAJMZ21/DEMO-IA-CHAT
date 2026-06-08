# Arquitectura del Sistema

## Capas

### Capa 1 — Frontend (Next.js)
Login, dashboard, chat, reportes, historial. Comunicación vía Axios + React Query.

### Capa 2 — API Gateway (FastAPI)
Validación Pydantic, JWT, RBAC, rate limiting, rutas REST, Swagger.

### Capa 3 — Motor IA
Clasificación de intención, extracción de parámetros, análisis de resultados. Proveedores intercambiables.

### Capa 4 — Acceso Seguro a Datos
Repository Pattern. Consultas predefinidas SQLAlchemy. **Sin SQL libre por parte de la IA.**

### Capa 5 — Procesamiento (Celery + Redis)
Generación asíncrona de PDFs con WeasyPrint.

## Flujo Chat

```
Usuario → POST /chat/send → IntentClassifier → Repositorio → MySQL
                          → ResponseBuilder (IA) → Historial → Respuesta
```

## Seguridad

- JWT (access 15 min, refresh 7 días)
- bcrypt para contraseñas
- RBAC por rol
- Rate limiting (login 60/min, chat 30/min)
- Auditoría de acciones críticas

## Infraestructura Docker

mysql, redis, ollama, backend, celery_worker, frontend

Ver [diagrama_componentes.md](diagrama_componentes.md) y [diagrama_flujo.md](diagrama_flujo.md).
