# Diagrama de Flujo

## Login

```mermaid
sequenceDiagram
    participant U as Usuario
    participant FE as Frontend
    participant API as FastAPI
    participant DB as MySQL

    U->>FE: email + password
    FE->>API: POST /auth/login
    API->>DB: verificar usuario
    API-->>FE: access + refresh JWT
    FE->>FE: guardar tokens
    FE-->>U: redirect dashboard
```

## Generación de reporte PDF

```mermaid
sequenceDiagram
    participant U as Usuario
    participant API as FastAPI
    participant C as Celery
    participant DB as MySQL
    participant IA as Ollama

    U->>API: POST /reportes/semanal
    API->>DB: crear reporte (pendiente)
    API->>C: enqueue generate_pdf
    API-->>U: task_id
    C->>DB: consultar ventas
    C->>IA: generar conclusiones
    C->>C: WeasyPrint PDF
    C->>DB: actualizar (completado)
    U->>API: GET /reportes/pdf/{id}
    API-->>U: archivo PDF
```

## Chat con datos reales

```mermaid
flowchart TD
    A[Mensaje usuario] --> B[Clasificar intención]
    B --> C{Intención}
    C -->|VENTAS_SUCURSAL| D[obtener_ventas_sucursal]
    C -->|METODOS_PAGO| E[obtener_metodos_pago]
    C -->|COMPARATIVO| F[obtener_comparativo_periodos]
    C -->|KPI| G[obtener_resumen_dashboard]
    D --> H[Analizar con IA]
    E --> H
    F --> H
    G --> H
    H --> I[Respuesta Markdown]
    I --> J[Guardar historial]
```
