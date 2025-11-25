# Diagrama de Flujo del Proyecto Improver

```mermaid
graph LR
    %% Inputs
    File1[Resumen del<br/>Proyecto]
    File2[Documento de<br/>Requerimientos]
    File3[Requerimientos<br/>Extras]
    Resources[(Recursos<br/>K8S/OpenAPI)]

    %% Framework Core
    FRAMEWORK[Modular Improver<br/>Framework]

    %% Modules
    LOADER[FileLoader<br/>Carga Archivos]
    COMPARATOR[RequirementsComparator<br/>Análisis LLM]
    DETECTOR[K8sOpenApiDetector<br/>Detección + Recursos]
    GENERATOR[RequirementsGenerator<br/>Generación Final]

    %% Output
    OUTPUT[Documento Final<br/>Actualizado]

    %% Flow
    File1 --> LOADER
    File2 --> LOADER
    File3 -.-> LOADER

    LOADER --> FRAMEWORK
    FRAMEWORK --> COMPARATOR
    FRAMEWORK --> DETECTOR

    COMPARATOR --> GENERATOR
    DETECTOR --> GENERATOR
    Resources -.->|si faltan| DETECTOR

    GENERATOR --> OUTPUT

    %% Styling
    classDef input fill:#4A90E2,stroke:#2E5C8A,stroke-width:2px,color:#fff
    classDef framework fill:#E74C3C,stroke:#A93226,stroke-width:2px,color:#fff
    classDef module fill:#FF8C42,stroke:#C96A2E,stroke-width:2px,color:#fff
    classDef output fill:#27AE60,stroke:#1E8449,stroke-width:2px,color:#fff
    classDef resource fill:#95A5A6,stroke:#5D6D7E,stroke-width:2px,color:#fff

    class File1,File2,File3 input
    class FRAMEWORK framework
    class LOADER,COMPARATOR,DETECTOR,GENERATOR module
    class OUTPUT output
    class Resources resource
```

## Flujo del Sistema

**Entrada** → **FileLoader** → **Framework** → **Análisis Paralelo** → **Generación** → **Salida**

### Módulos

1. **FileLoader**: Carga File1 (proyecto), File2 (requerimientos), File3 (extras opcionales)
2. **RequirementsComparator**: Compara proyecto vs requerimientos usando Claude LLM
3. **K8sOpenApiDetector**: Detecta tecnologías y carga recursos K8S/OpenAPI si faltan
4. **RequirementsGenerator**: Genera documento final con requerimientos actualizados

### Stack Técnico

- **LangGraph**: Orquestación de módulos
- **Anthropic Claude**: Análisis inteligente
- **Python TypedDict**: Gestión de estado
