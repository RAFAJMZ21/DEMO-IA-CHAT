# Chat Reportes IA

Plataforma web empresarial para consultar ventas en lenguaje natural, generar análisis con IA y producir reportes ejecutivos en PDF.

## Stack

- **Backend:** Python, FastAPI, SQLAlchemy, Celery, Redis
- **Frontend:** React, Next.js 14, Tailwind CSS, Chart.js, React Query
- **Base de datos:** MySQL 8
- **IA:** Ollama (Llama 3.1 8B) con abstracción para OpenAI y Claude

## Inicio rápido con Docker

```bash
cp .env.example .env
docker-compose up -d --build
```

Servicios:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- Swagger: http://localhost:8000/docs
- MySQL: localhost:3306
- Ollama: localhost:11434

### Post-inicialización

```bash
# Descargar modelo Ollama
docker exec iachat_ollama ollama pull llama3.1:8b

# Generar contraseñas bcrypt y ventas de prueba
docker exec iachat_backend python /app/../scripts/seed_data.py
```

## Credenciales demo

| Rol | Email | Password |
|-----|-------|----------|
| Administrador | admin@empresa.com | Admin123! |
| Analista | analista@empresa.com | Analista123! |
| Director | director@empresa.com | Director123! |

## Arquitectura

```
Frontend (Next.js) → API Gateway (FastAPI) → Motor IA → Repositorios → MySQL
                                              ↓
                                         Celery + Redis → PDF (WeasyPrint)
```

La IA **no ejecuta SQL libre**. Solo clasifica intenciones y selecciona consultas predefinidas del repositorio.

## Desarrollo local

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Tests

```bash
pip install -r backend/requirements-dev.txt
pytest tests/ -v
```

## Documentación

- [Manual Técnico](docs/manual_tecnico.md)
- [Manual de Usuario](docs/manual_usuario.md)
- [Arquitectura](docs/arquitectura.md)
- [Diccionario de Datos](database/diccionario_datos.md)

## Variables de entorno

Ver [.env.example](.env.example) para la lista completa.

## Licencia

Proyecto académico UTVT.
