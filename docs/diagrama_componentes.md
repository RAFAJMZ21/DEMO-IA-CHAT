# Diagrama de Componentes

```mermaid
flowchart LR
    subgraph frontend [Frontend]
        Pages[Pages_NextJS]
        Components[Components]
        Hooks[React_Query_Hooks]
    end

    subgraph backend [Backend_FastAPI]
        API[API_Routes]
        Services[Services]
        AI[AI_Engine]
        Repos[Repositories]
    end

    subgraph workers [Workers]
        Celery[Celery]
        PDF[WeasyPrint]
    end

    subgraph data [Data]
        MySQL[(MySQL)]
        Redis[(Redis)]
        Ollama[Ollama]
    end

    Pages --> Hooks --> API
    API --> Services
    Services --> AI
    Services --> Repos
    AI --> Ollama
    Repos --> MySQL
    Services --> Celery
    Celery --> Redis
    Celery --> PDF
    PDF --> MySQL
```

## Componentes principales

| Componente | Responsabilidad |
|------------|-----------------|
| `auth.py` | Login, JWT, registro admin |
| `chat.py` | Envío mensajes, historial |
| `IntentClassifier` | Mapeo NL → intención |
| `VentasRepository` | Consultas predefinidas |
| `PDFGenerator` | HTML → PDF |
| `generate_pdf_task` | Task Celery async |
