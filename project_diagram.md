# Diagrama de Flujo del Proyecto Improver

```mermaid
graph LR
    %% Input Files
    File1[📄 File 1<br/>Resumen del Proyecto<br/>Project Summary]
    File2[📄 File 2<br/>Documento de<br/>Requerimientos]
    File3[📄 File 3 Opcional<br/>Requerimientos<br/>Extras del Usuario]

    %% Resources
    K8S_RES[📦 Recursos K8S<br/>resources/K8S.md]
    OPENAPI_RES[📦 Recursos OpenAPI<br/>resources/OpenApi.md]

    %% Core Framework
    FRAMEWORK[🎯 ModularImproverFramework<br/>Orquestador Principal<br/>Gestión de Dependencias]

    %% Modules
    FILE_LOADER[🟢 FileLoaderModule<br/>Carga de Archivos]
    REQ_COMPARATOR[🟠 RequirementsComparatorModule<br/>Comparación con LLM]
    K8S_DETECTOR[🟠 K8sOpenApiDetectorModule<br/>Detección de Tecnologías]
    REQ_GENERATOR[🟣 RequirementsGeneratorModule<br/>Generación Final]

    %% LLM Client
    LLM[🤖 Anthropic Claude<br/>LLM Client<br/>Análisis Inteligente]

    %% Intermediate Results
    COMPARISON[📊 Análisis de Comparación<br/>✓ Requerimientos Cumplidos<br/>✗ Requerimientos Faltantes]
    DETECTION[🔍 Detección de Stack<br/>K8S Present: bool<br/>OpenAPI Present: bool]
    FILE3_GEN[📝 File3 Generado<br/>Si no existe]

    %% Final Output
    FINAL_DOC[📋 Documento Final<br/>Requerimientos Actualizados<br/>Marcados como NEW]

    %% Connections - Input Phase
    File1 --> FILE_LOADER
    File2 --> FILE_LOADER
    File3 -.->|opcional| FILE_LOADER

    %% Framework orchestration
    FILE_LOADER --> FRAMEWORK
    FRAMEWORK --> REQ_COMPARATOR
    FRAMEWORK --> K8S_DETECTOR

    %% Requirements Comparison Flow
    FILE_LOADER -->|File1 + File2| REQ_COMPARATOR
    REQ_COMPARATOR -->|usa| LLM
    REQ_COMPARATOR --> COMPARISON

    %% K8S/OpenAPI Detection Flow
    FILE_LOADER -->|File1| K8S_DETECTOR
    K8S_DETECTOR -->|usa| LLM
    K8S_DETECTOR --> DETECTION

    %% Resource Loading (conditional)
    K8S_RES -.->|si K8S ausente| K8S_DETECTOR
    OPENAPI_RES -.->|si OpenAPI ausente| K8S_DETECTOR
    K8S_DETECTOR -.->|genera si falta| FILE3_GEN

    %% Requirements Generation Flow
    COMPARISON --> REQ_GENERATOR
    DETECTION --> REQ_GENERATOR
    FILE_LOADER -->|File2 + File3| REQ_GENERATOR
    FILE3_GEN -.-> REQ_GENERATOR
    REQ_GENERATOR -->|usa| LLM

    %% Final output
    REQ_GENERATOR --> FINAL_DOC

    %% Styling
    classDef inputFiles fill:#4A90E2,stroke:#2E5C8A,stroke-width:2px,color:#fff
    classDef modules fill:#50C878,stroke:#2D7A4A,stroke-width:2px,color:#fff
    classDef llmModules fill:#FF8C42,stroke:#C96A2E,stroke-width:2px,color:#fff
    classDef generatorModule fill:#9B59B6,stroke:#6C3A7C,stroke-width:2px,color:#fff
    classDef framework fill:#E74C3C,stroke:#A93226,stroke-width:3px,color:#fff
    classDef llm fill:#F39C12,stroke:#B8750A,stroke-width:2px,color:#fff
    classDef results fill:#3498DB,stroke:#21618C,stroke-width:2px,color:#fff
    classDef resources fill:#95A5A6,stroke:#5D6D7E,stroke-width:2px,color:#fff
    classDef output fill:#27AE60,stroke:#1E8449,stroke-width:3px,color:#fff

    class File1,File2,File3 inputFiles
    class FILE_LOADER modules
    class REQ_COMPARATOR,K8S_DETECTOR llmModules
    class REQ_GENERATOR generatorModule
    class FRAMEWORK framework
    class LLM llm
    class COMPARISON,DETECTION,FILE3_GEN results
    class K8S_RES,OPENAPI_RES resources
    class FINAL_DOC output
```

## Descripción del Flujo

### 1️⃣ **Fase de Carga (FileLoaderModule)**
- Carga los 3 archivos de entrada:
  - **File1**: Resumen/análisis del proyecto (ej: salida del CodeAnalyzer)
  - **File2**: Documento de requerimientos existente
  - **File3**: Requerimientos extras del usuario (opcional)

### 2️⃣ **Fase de Comparación (RequirementsComparatorModule)**
- Compara el resumen del proyecto (File1) contra los requerimientos (File2)
- Usa **Anthropic Claude** para análisis inteligente
- Identifica:
  - ✅ Requerimientos cumplidos
  - ❌ Requerimientos faltantes

### 3️⃣ **Fase de Detección (K8sOpenApiDetectorModule)**
- Detecta presencia de tecnologías en el proyecto:
  - Kubernetes (K8S)
  - OpenAPI specifications
- Si NO están presentes y File3 está vacío:
  - Carga automáticamente `resources/K8S.md`
  - Carga automáticamente `resources/OpenApi.md`

### 4️⃣ **Fase de Generación (RequirementsGeneratorModule)**
- Genera el documento final de requerimientos actualizados
- Combina:
  - Requerimientos originales (File2)
  - Requerimientos faltantes identificados (marcados con `[NEW]`)
  - Requerimientos adicionales (File3 o recursos cargados)
- Incluye paso de **validación** del documento generado

## Arquitectura Modular

### **ModularImproverFramework**
- Orquestador central del sistema
- Gestión de dependencias entre módulos
- Resolución topológica de orden de ejecución
- Basado en **LangGraph** para flujos complejos

### **Módulos Registrados**
Cada módulo implementa la interfaz `ImproverModule`:
- `module_name`: Identificador único
- `dependencies`: Lista de dependencias
- `add_nodes_to_graph()`: Añade nodos al grafo
- `process()`: Lógica de procesamiento

### **Estado Compartido (CoreImproverState)**
TypedDict que mantiene:
- Contenido de archivos
- Resultados de análisis
- Flags de detección
- Documento final generado
- Control de errores

## Tecnologías Utilizadas

- **LangGraph**: Framework para orquestación de agentes
- **Anthropic Claude**: LLM para análisis inteligente
- **Python TypedDict**: Gestión de estado con tipos
- **Sistema Modular**: Arquitectura extensible
