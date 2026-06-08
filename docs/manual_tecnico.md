# Manual Técnico — Chat Reportes IA

## Requisitos

- Docker 24+ y Docker Compose v2
- 8 GB RAM mínimo (16 GB recomendado con Ollama)
- Node.js 20+ (desarrollo frontend local)
- Python 3.12+ (desarrollo backend local)

## Instalación

1. Clonar repositorio
2. Copiar `.env.example` a `.env`
3. Ejecutar `docker-compose up -d --build`
4. Descargar modelo: `docker exec iachat_ollama ollama pull llama3.1:8b`
5. Ejecutar seed: `python scripts/seed_data.py` (con DATABASE_URL apuntando a MySQL)

## Estructura del backend

```
backend/app/
├── api/          # Rutas REST
├── ai/           # Motor IA y proveedores
├── core/         # Seguridad, rate limiting
├── models/       # SQLAlchemy ORM
├── repositories/ # Acceso seguro a datos
├── services/     # Lógica de negocio
├── tasks/        # Celery workers
└── pdf/          # Generación PDF
```

## Variables de entorno

| Variable | Descripción | Default |
|----------|-------------|---------|
| DATABASE_URL | Conexión SQLAlchemy | mysql+pymysql://... |
| REDIS_URL | Broker Celery | redis://redis:6379/0 |
| JWT_SECRET | Clave firma JWT | (cambiar en prod) |
| AI_PROVIDER | ollama, openai, claude | ollama |
| AI_MODEL | Modelo Ollama | llama3.1:8b |
| OLLAMA_BASE_URL | URL Ollama | http://ollama:11434 |

## Cambiar proveedor de IA

```env
AI_PROVIDER=openai
OPENAI_API_KEY=sk-...
OPENAI_MODEL=gpt-4o
```

Reiniciar backend tras cambiar variables.

## Troubleshooting Ollama

- **Timeout en chat:** Aumentar timeout en `llama_provider.py` o usar GPU
- **Modelo no encontrado:** `ollama pull llama3.1:8b`
- **Fallback activo:** Si Ollama no responde, el sistema usa clasificación por reglas

## Celery

Worker procesa generación de PDFs de forma asíncrona.

```bash
celery -A app.tasks.celery_app worker --loglevel=info
```

## WeasyPrint

Requiere librerías del sistema (libpango, libcairo). Instaladas en Dockerfile backend.

## Migraciones

Schema inicial en `database/schema.sql`. Para cambios futuros, usar Alembic.

## Despliegue producción

1. Cambiar JWT_SECRET y CSRF_SECRET
2. Configurar SMTP para recuperación de contraseña
3. Usar HTTPS con reverse proxy (nginx en `docker/nginx/`)
4. Limitar CORS_ORIGINS al dominio real
