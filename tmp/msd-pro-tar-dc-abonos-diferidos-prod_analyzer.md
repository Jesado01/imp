# Migration Guide: msd-pro-tar-dc-abonos-diferidos-prod

## 1. Executive Summary
- **Language:** Java
- **Framework:** Quarkus with CDI, JAX-RS, gRPC, and MicroProfile
- **Primary Purpose:** Microservice for managing deferred payment calculations, consultations, and generation for Diners Club credit cards with AS400 system integration.

## 2. System Architecture
### Component Relationships
```mermaid
graph TD;
    A[REST API Layer] --> B[Application Services];
    B --> C[Domain Services];
    C --> D[Repository Layer];
    D --> E[Infrastructure Services];
    E --> F{AS400 System};
    E --> G{gRPC Services};
    E --> H{Message Queues};
    
    A --> I[CalcularAbonoResource];
    A --> J[ConsultarAbonoResource];
    A --> K[GenerarAbonoResource];
    
    I --> L[CalcularAbonoQueryService];
    J --> M[ConsultarAbonoQueryService];
    K --> N[GenerarAbonoQueryService];
    
    L --> O[CalcularAbonoRepository];
    M --> P[ConsultarAbonoRepository];
    N --> Q[GenerarAbonoRepository];
    
    Q --> R[TransferenciaFondosGrpcService];
    Q --> S[AsentarPagoTarjetasGrpcService];
    Q --> T[Event Publishers];
    
    T --> U[CrearCasoPSManager];
    T --> V[NotificarAbonoManager];
    T --> W[ReversoT24Manager];
    
    E --> X[Encryption Services];
    X --> Y[CifradoEntrada];
    X --> Z[CifradoRespuesta];
```
### High-Level Analysis
The system follows a Domain-Driven Design (DDD) architecture with clear separation between REST API layer, application services, domain logic, and infrastructure. It integrates with legacy AS400 systems for core business operations while providing modern REST and gRPC interfaces. The architecture includes comprehensive event publishing for audit trails, notifications, and system integrations.

## 3. Endpoints

### REST API Endpoints

**Endpoint 1**
Endpoint URL: /productos/v1/tarjetas-credito/abonos-diferidos/total/calcula
Protocol: HTTP POST
Style: REST/JSON
Operation: invocarAS400

Request Structure:
```json
{
  "RequestMs<DinBodyRequestCalcularAbono>": {
    "entidad": "string (required)",
    "marca": "string (required)",
    "tipoTarjeta": "string (required)",
    "numeroTarjeta": "string (required)",
    "numeroIdentificacion": "string (required)",
    "usuarioGenerico": "string (required)",
    "usuarioBiometrico": "string (optional)",
    "listaDiferidosCalcularAbonos": [
      {
        "numeroTarjetaDiferido": "string",
        "codigoEstablecimiento": "string",
        "nombreEstablecimiento": "string",
        "numeroBoleta": "string",
        "numeroRecap": "string",
        "numeroVale": "string",
        "fechaVale": "string",
        "codigoAjuste": "string",
        "montoAbono": "string",
        "valorTotalDiferido": "string",
        "saldoPendienteFecha": "string",
        "valorCuota": "string",
        "numeroCuotaPendiente": "string",
        "numeroTotalCuotas": "string",
        "codigoMoneda": "string",
        "tipoDiferido": "string",
        "codigoUnico": "string",
        "saldoPendiente": "string",
        "saldoPendienteAbono": "string",
        "valorCuotaAbono": "string"
      }
    ]
  }
}
```

Response Structure:
```json
{
  "ResponseMs<DinBodyResponseCalcularAbono>": {
    "codigoTransaccion": "string",
    "descripcionEstado": "string",
    "fecha": "string",
    "hora": "string",
    "listaDiferidosCalcularAbonos": [
      {
        "numeroTarjetaDiferido": "string",
        "codigoEstablecimiento": "string",
        "nombreEstablecimiento": "string",
        "numeroBoleta": "string",
        "numeroRecap": "string",
        "numeroVale": "string",
        "fechaVale": "string",
        "codigoAjuste": "string",
        "montoAbono": "string",
        "valorTotalDiferido": "string",
        "saldoPendienteFecha": "string",
        "valorCuota": "string",
        "numeroCuotaPendiente": "string",
        "numeroTotalCuotas": "string",
        "codigoMoneda": "string",
        "tipoDiferido": "string",
        "codigoUnico": "string",
        "saldoPendiente": "string",
        "saldoPendienteAbono": "string",
        "valorCuotaAbono": "string"
      }
    ]
  }
}
```

**Endpoint 2**
Endpoint URL: /productos/v1/tarjetas-credito/abonos-diferidos/consulta
Protocol: HTTP POST
Style: REST/JSON
Operation: invocarAS400

Request Structure:
```json
{
  "RequestMs<DinBodyRequestConsultarAbono>": {
    "entidad": "string (required)",
    "marca": "string (required)",
    "tipoTarjeta": "string (required)",
    "numeroTarjeta": "string (required)",
    "numeroIdentificacion": "string (required)",
    "filtroBusqueda": "string (optional)"
  }
}
```

Response Structure:
```json
{
  "ResponseMs<DinBodyResponseConsultarAbono>": {
    "usuarioGenerico": "string",
    "urlImagen": "string",
    "listaDiferidosAbonar": [
      {
        "nombreProducto": "string",
        "tipoTarjeta": "string",
        "numeroTarjeta": "string",
        "numeroTarjetaBandera": "string",
        "nombreTarjeta": "string",
        "nombreEstablecimiento": "string",
        "valorTotalDiferido": "string",
        "numeroCuotasPendientes": "string",
        "numeroTotalCuotas": "string",
        "valorCuota": "string",
        "saldoPendienteFecha": "string",
        "numeroTarjetaDiferido": "string",
        "codigoEstablecimiento": "string",
        "numeroBoleta": "string",
        "numeroRecap": "string",
        "numeroVale": "string",
        "fechaVale": "string",
        "codigoAjuste": "string",
        "codigoMoneda": "string",
        "tipoDiferido": "string",
        "codigoUnico": "string",
        "saldoPendiente": "string"
      }
    ]
  }
}
```

**Endpoint 3**
Endpoint URL: /productos/v1/tarjetas-credito/abonos-diferidos/genera
Protocol: HTTP POST
Style: REST/JSON
Operation: invocarAS400

Request Structure:
```json
{
  "RequestMs<DinBodyRequestGenerarAbono>": {
    "entidad": "string (required)",
    "marca": "string (required)",
    "tipoTarjeta": "string (required)",
    "numeroTarjeta": "string (required)",
    "numeroIdentificacion": "string (required)",
    "tipoIdentificacion": "string (required)",
    "usuarioGenerico": "string (required)",
    "usuarioBiometrico": "string (optional)",
    "pagoBancoDiners": "string (required)",
    "numeroCuenta": "string (optional)",
    "codigoConcepto": "string (optional)",
    "descripcionConcepto": "string (optional)",
    "detalleClienteFondos": "string (optional)",
    "totalAPagar": "string (required)",
    "tipoCuenta": "string (required)",
    "nombreCliente": "string (required)",
    "codigoBanco": "string (required)",
    "pi": "string (optional)",
    "montoTotalDebitarNoti": "string (optional)",
    "listaDiferidosAbonar": [
      {
        "numeroTarjetaDiferido": "string",
        "codigoEstablecimiento": "string",
        "nombreEstablecimiento": "string",
        "numeroBoleta": "string",
        "numeroRecap": "string",
        "numeroVale": "string",
        "fechaVale": "string",
        "codigoAjuste": "string",
        "montoAbono": "string",
        "valorTotalDiferido": "string",
        "saldoPendienteFecha": "string",
        "valorCuota": "string",
        "numeroCuotaPendiente": "string",
        "numeroTotalCuotas": "string",
        "codigoMoneda": "string",
        "tipoDiferido": "string",
        "codigoUnico": "string",
        "saldoPendiente": "string",
        "saldoPendienteAbono": "string",
        "valorCuotaAbono": "string"
      }
    ]
  }
}
```

Response Structure:
```json
{
  "ResponseMs<DinBodyResponseGenerarAbono>": {
    "codigoTransaccion": "string",
    "descripcionEstado": "string",
    "fecha": "string",
    "hora": "string",
    "listaDiferidosAbonar": [
      {
        "numeroTarjetaDiferido": "string",
        "codigoEstablecimiento": "string",
        "nombreEstablecimiento": "string",
        "numeroBoleta": "string",
        "numeroRecap": "string",
        "numeroVale": "string",
        "fechaVale": "string",
        "codigoAjuste": "string",
        "montoAbono": "string",
        "valorTotalDiferido": "string",
        "saldoPendienteFecha": "string",
        "valorCuota": "string",
        "numeroCuotaPendiente": "string",
        "numeroTotalCuotas": "string",
        "codigoMoneda": "string",
        "tipoDiferido": "string",
        "codigoUnico": "string",
        "saldoPendiente": "string",
        "saldoPendienteAbono": "string",
        "valorCuotaAbono": "string"
      }
    ]
  }
}
```

### gRPC Service Endpoints

**Endpoint 4**
Endpoint URL: PagoTarjeta.consultarValidacion
Protocol: gRPC
Style: RPC
Operation: consultarValidacion

Request Structure:
```protobuf
message PagoTarjetaRequest {
  Header header = 1;
  BodyRequestPagoTarjeta body = 2;
}
```

Response Structure:
```protobuf
message PagoTarjetaResponse {
  Header header = 1;
  BodyResponsePagoTarjeta body = 2;
  Error error = 3;
}
```

**Endpoint 5**
Endpoint URL: PagoTransferencia.pagoTransferencia
Protocol: gRPC
Style: RPC
Operation: pagoTransferencia

Request Structure:
```protobuf
message PagoTransferenciaRequest {
  Header header = 1;
  BodyRequestPagoTransferencia body = 2;
}
```

Response Structure:
```protobuf
message PagoTransferenciaResponse {
  Header header = 1;
  BodyResponsePagoTransferencia body = 2;
  Error error = 3;
}
```

## 4. External Dependencies

### Dependencies

**Dependency 1**
Name: AS400/iSeries Integration
Purpose: Legacy mainframe system integration for core business operations (BCNAMS062 program)
Shared Libraries: As400Cao, As400Gestor REST clients
Interaction Points: CalcularAbonoRepository, ConsultarAbonoRepository, GenerarAbonoRepository
Logging/Monitoring: Custom exception mapping with AS400CaoProviderMapper, AS400GestorProviderMapper

**Dependency 2**
Name: gRPC Services (Payment Processing)
Purpose: Modern microservice integration for payment validation and fund transfers
Shared Libraries: PagoTarjetaGrpc, TransferenciaFondosGrpc
Interaction Points: AsentarPagoTarjetasGrpcService, TransferenciaFondosGrpcService
Logging/Monitoring: @DinLoggerGRPC annotation, timeout configurations (25 seconds)

**Dependency 3**
Name: Message Queue System (AMQP)
Purpose: Event-driven architecture for audit trails, notifications, and system integrations
Shared Libraries: MicroProfile Reactive Messaging
Interaction Points: CrearCasoPSManager, LogManager, NotificarAbonoManager, ReversoT24Manager
Logging/Monitoring: Channel-based messaging with completion callbacks and error handling

**Dependency 4**
Name: Encryption Services
Purpose: Secure handling of sensitive data (card numbers, customer information)
Shared Libraries: CifradoEntrada, CifradoRespuesta services
Interaction Points: All repository implementations for data encryption/decryption
Logging/Monitoring: AES256 and RSA encryption with key management

**Dependency 5**
Name: T24 Banking System
Purpose: Core banking system integration for payment reversals and transaction processing
Shared Libraries: ReversoT24Manager, IReversoT24 interface
Interaction Points: GenerarAbonoRepository for transaction reversal scenarios
Logging/Monitoring: Event-based reversal publishing with error handling

## 5. High-level Flow
```mermaid
sequenceDiagram
    participant Client
    participant REST_API
    participant App_Service
    participant Repository
    participant AS400
    participant gRPC_Service
    participant Message_Queue
    participant Encryption

    Client->>REST_API: POST /abonos-diferidos/genera
    REST_API->>App_Service: generarAbono(request)
    App_Service->>Repository: generarAbono(request)
    Repository->>Encryption: cifrarDatos(cardNumber)
    Encryption-->>Repository: encryptedData
    Repository->>gRPC_Service: pagoTransferencia(request)
    gRPC_Service-->>Repository: transferResponse
    Repository->>AS400: ejecutar(BCNAMS062)
    AS400-->>Repository: as400Response
    Repository->>gRPC_Service: consultarValidacion(request)
    gRPC_Service-->>Repository: validationResponse
    Repository->>Message_Queue: publish(auditEvent)
    Repository->>Message_Queue: publish(notificationEvent)
    Repository->>Encryption: decifrarDatos(response)
    Encryption-->>Repository: decryptedResponse
    Repository-->>App_Service: finalResponse
    App_Service-->>REST_API: response
    REST_API-->>Client: HTTP 200 + JSON Response
```

The application processes deferred payment operations through a multi-step flow involving encryption, gRPC service calls, AS400 integration, validation, and event publishing for audit and notification purposes.

## 6. Quantitative Metadata
Total Endpoints: 5
Total External Components: 5