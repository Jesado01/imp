# Directory Content: msd-pro-tar-dc-abonos-diferidos-prod

Generated on: 2025-09-18 16:41:51

## 📊 Metadata

- **Total Documents**: 214
- **Processed Text Files**: 204
- **Skipped Files**: 10
- **Error Files**: 0
- **Total Characters**: 714,196
- **Encoding Used**: utf-8

### File Types Breakdown

- **.java**: 146 files
- **.properties**: 12 files
- **.yaml**: 12 files
- **.json**: 8 files
- **.xml**: 8 files
- **.feature**: 6 files
- **.proto**: 4 files
- **.js**: 4 files
- **.jvm**: 2 files
- **.legacy-jar**: 2 files
- **.native**: 2 files
- **.native-distroless**: 2 files
- **.json_**: 2 files
- **(no extension)**: 2 files
- **.md**: 2 files

### 🤖 LLM Text Detection Results

File extensions analyzed by LLM for text readability:

**Text-readable extensions found:**
- .feature
- .java
- .js
- .json
- .json_
- .md
- .properties
- .proto
- .xml
- .yaml

## 📁 Directory Structure

```
msd-pro-tar-dc-abonos-diferidos-prod/
├── application
│   ├── src
│   │   ├── main
│   │   │   ├── docker
│   │   │   │   ├── Dockerfile.jvm (2.2KB)
│   │   │   │   ├── Dockerfile.legacy-jar (2.0KB)
│   │   │   │   ├── Dockerfile.native (789.0B)
│   │   │   │   └── Dockerfile.native-distroless (633.0B)
│   │   │   ├── java
│   │   │   │   └── ec
│   │   │   │       └── com
│   │   │   │           └── dinersclub
│   │   │   │               └── dddmodules
│   │   │   │                   └── application
│   │   │   │                       ├── cqrs
│   │   │   │                       │   └── queries
│   │   │   │                       │       ├── CalcularAbonoQueryServiceImpl.java (1.2KB)
│   │   │   │                       │       ├── ConsultarAbonoQueryServiceImpl.java (1.2KB)
│   │   │   │                       │       ├── GenerarAbonoQueryServiceImpl.java (1.2KB)
│   │   │   │                       │       ├── ICalcularAbonoQueryService.java (614.0B)
│   │   │   │                       │       ├── IConsultarAbonoQueryService.java (619.0B)
│   │   │   │                       │       └── IGenerarAbonoQueryService.java (603.0B)
│   │   │   │                       └── rest
│   │   │   │                           ├── CalcularAbonoResource.java (1.9KB)
│   │   │   │                           ├── ConsultarAbonoResource.java (1.9KB)
│   │   │   │                           └── GenerarAbonoResource.java (1.9KB)
│   │   │   └── resources
│   │   │       ├── META-INF
│   │   │       │   └── openapi.json_ (13.5KB)
│   │   │       └── application-dev.properties (968.0B)
│   │   └── test
│   │       ├── java
│   │       │   └── ec
│   │       │       └── com
│   │       │           └── dinersclub
│   │       │               └── test
│   │       │                   └── extensiones
│   │       │                       ├── Input.java (1.1KB)
│   │       │                       └── Output.java (1.2KB)
│   │       └── resources
│   │           ├── inputs
│   │           │   └── CasoPruebaExito.json (408.0B)
│   │           ├── outputs
│   │           │   └── Afcrm117Exito.json (1.5KB)
│   │           └── application.properties (2.3KB)
│   └── pom.xml (6.0KB)
├── domain
│   ├── src
│   │   └── main
│   │       └── java
│   │           └── ec
│   │               └── com
│   │                   └── dinersclub
│   │                       └── dddmodules
│   │                           └── domain
│   │                               ├── calcular
│   │                               │   └── model
│   │                               │       ├── DiferidoAbonoCalcularRequest.java (7.3KB)
│   │                               │       ├── DiferidoAbonoCalcularResponse.java (8.1KB)
│   │                               │       ├── DinBodyRequestCalcularAbono.java (4.5KB)
│   │                               │       └── DinBodyResponseCalcularAbono.java (1.2KB)
│   │                               ├── consultar
│   │                               │   └── model
│   │                               │       ├── DiferidoAbonoConsultarResponse.java (8.8KB)
│   │                               │       ├── DinBodyRequestConsultarAbono.java (3.3KB)
│   │                               │       └── DinBodyResponseConsultarAbono.java (1.8KB)
│   │                               ├── generar
│   │                               │   └── model
│   │                               │       ├── DiferidoAbonoGenerarRequest.java (8.6KB)
│   │                               │       ├── DiferidoAbonoGenerarResponse.java (8.1KB)
│   │                               │       ├── DinBodyRequestGenerarAbono.java (9.6KB)
│   │                               │       └── DinBodyResponseGenerarAbono.java (2.4KB)
│   │                               └── repository
│   │                                   ├── ICalcularAbonoRepository.java (606.0B)
│   │                                   ├── IConsultarAbonoRepository.java (614.0B)
│   │                                   └── IGenerarAbonoRepository.java (598.0B)
│   └── pom.xml (603.0B)
├── infrastructure
│   ├── src
│   │   └── main
│   │       ├── java
│   │       │   └── ec
│   │       │       └── com
│   │       │           └── dinersclub
│   │       │               └── dddmodules
│   │       │                   └── infrastructure
│   │       │                       ├── calcular
│   │       │                       │   └── model
│   │       │                       │       ├── Bcnams062CalcularEntrada.java (4.0KB)
│   │       │                       │       ├── Bcnams062CalcularSalida.java (2.7KB)
│   │       │                       │       ├── CalcularBcnams062.java (9.3KB)
│   │       │                       │       ├── CalcularBcnams062Salida.java (1.0KB)
│   │       │                       │       ├── DiferidosAbonoCalcularEntrada.java (8.9KB)
│   │       │                       │       ├── DinBodyRequestCalcularBcnams062.java (1.2KB)
│   │       │                       │       └── DinBodyResponseCalcularBcnams062.java (1.1KB)
│   │       │                       ├── consultar
│   │       │                       │   └── model
│   │       │                       │       ├── Bcnams062ConsultarEntrada.java (3.7KB)
│   │       │                       │       ├── Bcnams062ConsultarSalida.java (3.8KB)
│   │       │                       │       ├── ConsultarBcnams062.java (10.0KB)
│   │       │                       │       ├── ConsultarBcnams062Salida.java (1.0KB)
│   │       │                       │       ├── DinBodyRequestConsultarBcnams062.java (1.2KB)
│   │       │                       │       └── DinBodyResponseConsultarBcnams062.java (1.2KB)
│   │       │                       ├── crearcaso
│   │       │                       │   └── model
│   │       │                       │       └── DinBodyRequestCreaCasoPS.java (3.8KB)
│   │       │                       ├── criptografia
│   │       │                       │   ├── CifradoEntrada.java (3.5KB)
│   │       │                       │   └── CifradoRespuesta.java (1.6KB)
│   │       │                       ├── events
│   │       │                       │   ├── crearcasops
│   │       │                       │   │   └── CrearCasoPSManager.java (1.1KB)
│   │       │                       │   ├── logs
│   │       │                       │   │   └── LogManager.java (888.0B)
│   │       │                       │   ├── notificar
│   │       │                       │   │   └── NotificarAbonoManager.java (1.1KB)
│   │       │                       │   └── reverso
│   │       │                       │       ├── IReversoT24.java (169.0B)
│   │       │                       │       ├── ReversoT24Manager.java (873.0B)
│   │       │                       │       └── ReversoT24Request.java (1.4KB)
│   │       │                       ├── extensiones
│   │       │                       │   ├── RequestBanredExt.java (355.0B)
│   │       │                       │   └── UtilitariosExt.java (1.6KB)
│   │       │                       ├── generar
│   │       │                       │   └── model
│   │       │                       │       ├── Bcnams062GenerarEntrada.java (3.8KB)
│   │       │                       │       ├── Bcnams062GenerarSalida.java (2.5KB)
│   │       │                       │       ├── DiferidosAbonoGenerarEntrada.java (8.9KB)
│   │       │                       │       ├── DinBodyRequestGenerarBcnams062.java (1.1KB)
│   │       │                       │       ├── DinBodyResponseGenerarBcnams062.java (1.1KB)
│   │       │                       │       ├── GenerarBcnams062.java (9.0KB)
│   │       │                       │       └── GenerarBcnams062Salida.java (1.0KB)
│   │       │                       ├── notificar
│   │       │                       │   └── model
│   │       │                       │       ├── DinBodyRequestNotificarAbono.java (8.5KB)
│   │       │                       │       └── ListaDiferidoAbonoRequest.java (7.8KB)
│   │       │                       ├── propiedades
│   │       │                       │   ├── Bcnams062Properties.java (4.9KB)
│   │       │                       │   └── ConfiguracionProperties.java (1.8KB)
│   │       │                       ├── providers
│   │       │                       │   ├── AS400CaoProviderMapper.java (2.0KB)
│   │       │                       │   ├── AS400GestorProviderMapper.java (2.0KB)
│   │       │                       │   └── ConectorT24ProviderMapper.java (3.1KB)
│   │       │                       ├── proxy
│   │       │                       │   ├── As400Cao.java (743.0B)
│   │       │                       │   └── As400Gestor.java (752.0B)
│   │       │                       ├── repository
│   │       │                       │   ├── CalcularAbonoRepository.java (18.8KB)
│   │       │                       │   ├── ConsultarAbonoRepository.java (15.8KB)
│   │       │                       │   └── GenerarAbonoRepository.java (25.8KB)
│   │       │                       ├── service
│   │       │                       │   ├── AsentarPagoTarjetasGrpcService.java (7.7KB)
│   │       │                       │   ├── CalcularAbonoServiceImpl.java (1.0KB)
│   │       │                       │   ├── ConsultarAbonoServiceImpl.java (1.1KB)
│   │       │                       │   ├── GenerarAbonoServiceImpl.java (1.0KB)
│   │       │                       │   └── TransferenciaFondosGrpcService.java (10.4KB)
│   │       │                       └── transferencia
│   │       │                           └── fondos
│   │       │                               └── model
│   │       ├── proto
│   │       │   ├── pago.proto (1.6KB)
│   │       │   └── transferencias.proto (2.5KB)
│   │       └── resources
│   │           ├── META-INF
│   │           │   ├── microprofile-config-dev.properties (3.3KB)
│   │           │   └── microprofile-config-test.properties (2.2KB)
│   │           └── commons-logging.properties (160.0B)
│   └── pom.xml (822.0B)
├── openshift
│   ├── test
│   │   └── Restful_Health_Check_Collection.json (1.7KB)
│   ├── configmap.cal.yaml (869.0B)
│   ├── configmap.dev.yaml (868.0B)
│   ├── configmap.gsf.yaml (869.0B)
│   ├── configmap.prod.yaml (865.0B)
│   ├── template-prod.yaml (6.5KB)
│   └── template.yaml (9.8KB)
├── sonar
│   └── maven-sonar-project.properties (217.0B)
├── test
│   ├── features
│   │   ├── step_definitions
│   │   │   └── apickli-gherkin.js (54.0B)
│   │   ├── support
│   │   │   └── init.js (369.0B)
│   │   ├── 1-basic.feature (906.0B)
│   │   ├── 2-error.feature (1.4KB)
│   │   └── 3-security.feature (1.3KB)
│   └── package.json (1.2KB)
├── Jenkinsfile (15.9KB)
├── pom.xml (8.1KB)
└── README.md (4.7KB)
```

## 📄 File Contents

File starts here
### 📝 `README.md`

**Size**: 4,642 characters

```markdown
<h1 align="center">
    <br>
	Micro Service Campañas
	<br>
  <a href="https://quarkus.io/"><img src="https://design.jboss.org/quarkus/logo/final/PNG/quarkus_logo_horizontal_rgb_1280px_default.png" alt="quarkus_logo_horizontal_rgb_1280px_default" width="100">
  </a>
  <a href="https://www.graalvm.org/"><img src="https://www.graalvm.org/resources/img/home/logo-coloured.svg" alt="graalvm" width="100">
  </a>
  <a href="https://www.docker.com/"><img src="https://upload.wikimedia.org/wikipedia/commons/thumb/4/4e/Docker_%28container_engine%29_logo.svg/1024px-Docker_%28container_engine%29_logo.svg.png" alt="docker" width="100">
  </a>
</h1>

<p align="center">
	<a href=""><img src="https://img.shields.io/badge/build-check status-green?logo=jenkins&logoColor=white&style=plastic" alt="Jenkins"></a>
  	<a href="https://apiservicechile.slack.com/ssb/redirect?entry_point=get_started"><img src="https://img.shields.io/badge/Slack-Join our channel-purple?logo=slack&style=plastic" alt="slack-99"></a>
  	<a><img src="https://img.shields.io/badge/Quarkus-v1.3.2-blue?logo=quarkus&style=plastic" alt="quarkus"></a>
  	<a><img src="https://img.shields.io/badge/GraalVM-20.3-orange?logo=java&style=plastic" alt="graalvm"></a>
</p>


## Table of Contents


## Descripción del servicio

Lo primero que debemos mencionar a modo introductorio y contextual es que es lo que se busca resolver con este proyecto/microservicio.

## Primeros pasos

En el apartado de **Getting started** debemos incluir todas las instrucciones referentes al proyecto. Como levantar una copia del mismo en nuestra maquina local para desarrollar y probar. Todo lo referente al despliegue debe ser mencionado en un apartado mas adelante que podra ser encontrado dentro de esta misma plantilla.

### Pre-requisitos

What things you need to install the software and how to install them
Aqui debemos responder a cabalidad que cosas necesitamos para poder instalar el software y como debemos instalarlo. Debemos incluir a continuacion fragmentos de codigo que permitan guiar este proceso.

```
Damos ejemplos...
```

### Instalación

Una serie de instrucciones paso a paso con ejemplos que permiten configurar/instalar un ambiente de prueba en la maquina del desarrollador que acude a este material.

#### paso 1

```
Damos un ejemplo.
```

#### paso n (repetimos)

```
hasta que terminemos el proceso.
```

*Podemos terminar este proceso, dando un ejemplo de como deberia quedar el entorno una vez configurado o el software corriendo.*

---

## Testing

Se debe explicar como se ejecutan las pruebas, si son automatizadas y de existir un reporte, como lo persistimos para quede traza del mismo.


### Tests Unitarios

Se explica brevemente que es lo que prueban estas pruebas y se muestra con ejemplo como llevar a cabo este proceso.

```
Damos ejemplos del proceso
```

### Tests de Integración

Se explica brevemente que es lo que prueban estas pruebas y se muestra con ejemplo como llevar a cabo este proceso.

```
Damos ejemplos del proceso
```

### Tests (n)

Se explica brevemente que es lo que prueban estas pruebas y se muestra con ejemplo como llevar a cabo este proceso.

```
Damos ejemplos del proceso
```

## Despliegue

En la seccion de despliegue debemos indicar los pasos a seguir y las herramientas involucradas en el proceso de despliegue.

### Herramientas:
* Herramienta 1
* Herramienta n


se comienza el proceso...

```
Damos ejemplos del proceso
```

## Construido con:
* [Quarkus](https://github.com/quarkusio/quarkus) - El framework utilizado.
* [Maven](https://maven.apache.org/) - La herramienta de compilacion.
* [GraalVM](https://www.graalvm.org/) - El runtime para el proceso compilación.
* [SDKman](https://sdkman.io/) - SDK Manager

## Versionamiento

PENDIENTE.

## Autores

* **Ricardo Santamaria** - *Initial work* - [gingrick](https://github.com/GingRick)
* **Eduardo Rosales** - *Initial work* - [skilledboy](https://github.com/skilledboy)

Vease tambien la lista [contribuidores](https://github.com/skilledboy/tarjeta-credito) quienes participaron en el proyecto.


## Contacto

Debemos mencionar los datos de contacto de quienes gestionan el proyecto:

* **Ricardo Santamaria** - [Escríbeme](ricardo.santamaria@apiservice.cl)

Adicionalmente, unete a la discucion en los canales de comunicacion:   <a href="https://apiservicechile.slack.com/ssb/redirect?entry_point=get_started"><img src="https://img.shields.io/badge/Slack-Join our channel-purple?logo=slack&style=plastic" alt="slack-99"></a>

## Contribución

Se debe especificar el proceso para empezar a trabajar sobre el proyecto y como se gestionan las contribuciones sobre el mismo.


```

---

File ends here
File starts here
### 📝 `application/pom.xml`

**Size**: 5,899 characters

```xml
<?xml version="1.0"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
	xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
	xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
	<modelVersion>4.0.0</modelVersion>
	<groupId>ec.com.dinersclub.dddmodules.application</groupId>
	<artifactId>application</artifactId>

	<packaging>jar</packaging>

	<parent>
		<groupId>ec.com.dinersclub.dddmodules</groupId>
		<artifactId>msd-pro-tar-dc-abonos-diferidos</artifactId>
		<version>0.0.0</version>
		<relativePath>../pom.xml</relativePath>
	</parent>

	<dependencies>
		<dependency>
			<groupId>ec.com.dinersclub.dddmodules.domain</groupId>
			<artifactId>domain</artifactId>
			<version>${project.parent.version}</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.dddmodules.infrastructure</groupId>
			<artifactId>infrastructure</artifactId>
			<version>${project.parent.version}</version>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-junit5</artifactId>
			<scope>test</scope>
		</dependency>
		<dependency>
			<groupId>io.rest-assured</groupId>
			<artifactId>rest-assured</artifactId>
			<scope>test</scope>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-grpc</artifactId>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-container-image-docker</artifactId>
		</dependency>
		<dependency>
			<groupId>org.jacoco</groupId>
			<artifactId>org.jacoco.agent</artifactId>
			<classifier>runtime</classifier>
			<scope>test</scope>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-junit5-mockito</artifactId>
			<scope>test</scope>
		</dependency>
		<dependency>
			<groupId>org.mockito</groupId>
			<artifactId>mockito-inline</artifactId>
			<scope>test</scope>
		</dependency>
	</dependencies>
	<build>
		<plugins>
			<plugin>
				<artifactId>maven-compiler-plugin</artifactId>
				<version>${compiler-plugin.version}</version>
				<configuration>
					<source>1.8</source>
					<target>1.8</target>
				</configuration>
			</plugin>
			<plugin>
				<artifactId>maven-surefire-plugin</artifactId>
				<version>${surefire-plugin.version}</version>
				<executions>
					<execution>
						<id>integration-tests</id>
						<phase>integration-test</phase>
						<goals>
							<goal>test</goal>
						</goals>
						<configuration>
							<excludedGroups>!integration</excludedGroups>
							<groups>integration</groups>
							<systemPropertyVariables>
								<jacoco-agent.destfile>${project.build.directory}/jacoco-it.exec</jacoco-agent.destfile>
							</systemPropertyVariables>
						</configuration>
					</execution>
				</executions>
				<configuration>
					<excludedGroups>integration</excludedGroups>
					<systemPropertyVariables>
						<jacoco-agent.destfile>${project.build.directory}/jacoco-ut.exec</jacoco-agent.destfile>
						<java.util.logging.manager>org.jboss.logmanager.LogManager</java.util.logging.manager>
						<maven.home>${maven.home}</maven.home>
					</systemPropertyVariables>
				</configuration>
			</plugin>
			<plugin>
				<groupId>io.quarkus</groupId>
				<artifactId>quarkus-maven-plugin</artifactId>
				<version>${quarkus-plugin.version}</version>
				<executions>
					<execution>
						<goals>
							<goal>build</goal>
						</goals>
					</execution>
				</executions>
			</plugin>
			<plugin>
				<groupId>org.jacoco</groupId>
				<artifactId>jacoco-maven-plugin</artifactId>
				<version>${jacoco.version}</version>
				<configuration>
					<excludes>
						<exclude>**/application/grpc**/*</exclude>
					</excludes>
				</configuration>
				<executions>
					<execution>
						<id>instrument-ut</id>
						<goals>
							<goal>instrument</goal>
						</goals>
					</execution>
					<execution>
						<id>restore-ut</id>
						<goals>
							<goal>restore-instrumented-classes</goal>
						</goals>
					</execution>
					<execution>
						<id>report-ut</id>
						<goals>
							<goal>report</goal>
						</goals>
						<configuration>
							<dataFile>${project.build.directory}/jacoco-ut.exec</dataFile>
							<outputDirectory>${project.reporting.outputDirectory}/jacoco-ut</outputDirectory>
						</configuration>
					</execution>
					<execution>
						<id>instrument-it</id>
						<phase>pre-integration-test</phase>
						<goals>
							<goal>instrument</goal>
						</goals>
					</execution>
					<execution>
						<id>restore-it</id>
						<phase>post-integration-test</phase>
						<goals>
							<goal>restore-instrumented-classes</goal>
						</goals>
					</execution>
					<execution>
						<id>report-it</id>
						<phase>post-integration-test</phase>
						<goals>
							<goal>report</goal>
						</goals>
						<configuration>
							<dataFile>${project.build.directory}/jacoco-it.exec</dataFile>
							<outputDirectory>${project.reporting.outputDirectory}/jacoco-it</outputDirectory>
						</configuration>
					</execution>
					<execution>
						<id>merge-results</id>
						<phase>verify</phase>
						<goals>
							<goal>merge</goal>
						</goals>
						<configuration>
							<fileSets>
								<fileSet>
									<directory>${project.build.directory}</directory>
									<includes>
										<include>*.exec</include>
									</includes>
								</fileSet>
							</fileSets>
							<destFile>${project.build.directory}/jacoco.exec</destFile>
						</configuration>
					</execution>
					<execution>
						<id>post-merge-report</id>
						<phase>verify</phase>
						<goals>
							<goal>report</goal>
						</goals>
						<configuration>
							<dataFile>${project.build.directory}/jacoco.exec</dataFile>
							<outputDirectory>${project.reporting.outputDirectory}/jacoco</outputDirectory>
						</configuration>
					</execution>
				</executions>
			</plugin>
		</plugins>
	</build>
</project>

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/CalcularAbonoQueryServiceImpl.java`

**Size**: 1,187 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyRequestCalcularAbono;
import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyResponseCalcularAbono;
import ec.com.dinersclub.dddmodules.domain.repository.ICalcularAbonoRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerException;
import ec.com.dinersclub.validador.violation.SimpleValidator;

@ApplicationScoped
public class CalcularAbonoQueryServiceImpl implements ICalcularAbonoQueryService {
	
	@Inject
	ICalcularAbonoRepository iCalcularAbonoRepository;

	@Inject
	SimpleValidator simpleValidator;

	@Override
	@DinLoggerException
	public ResponseMs<DinBodyResponseCalcularAbono> calcularAbono(
			RequestMs<DinBodyRequestCalcularAbono> command) throws AbstractMsExcepcion, IllegalAccessException {

		simpleValidator.ejecutar(command);

		return iCalcularAbonoRepository.calcularAbono(command);
	}

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/ConsultarAbonoQueryServiceImpl.java`

**Size**: 1,199 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyRequestConsultarAbono;
import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyResponseConsultarAbono;
import ec.com.dinersclub.dddmodules.domain.repository.IConsultarAbonoRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerException;
import ec.com.dinersclub.validador.violation.SimpleValidator;

@ApplicationScoped
public class ConsultarAbonoQueryServiceImpl implements IConsultarAbonoQueryService {

	@Inject
	IConsultarAbonoRepository iConsultarAbonoRepository;

	@Inject
	SimpleValidator simpleValidator;

	@Override
	@DinLoggerException
	public ResponseMs<DinBodyResponseConsultarAbono> consultarAbono(
			RequestMs<DinBodyRequestConsultarAbono> command) throws AbstractMsExcepcion, IllegalAccessException {

		simpleValidator.ejecutar(command);

		return iConsultarAbonoRepository.consultarAbono(command);
	}
}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/GenerarAbonoQueryServiceImpl.java`

**Size**: 1,173 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyResponseGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.repository.IGenerarAbonoRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerException;
import ec.com.dinersclub.validador.violation.SimpleValidator;

@ApplicationScoped
public class GenerarAbonoQueryServiceImpl implements IGenerarAbonoQueryService {
	
	@Inject
	IGenerarAbonoRepository iGenerarAbonoRepository;

	@Inject
	SimpleValidator simpleValidator;

	@Override
	@DinLoggerException
	public ResponseMs<DinBodyResponseGenerarAbono> generarAbono(
			RequestMs<DinBodyRequestGenerarAbono> command) throws AbstractMsExcepcion, IllegalAccessException {

		simpleValidator.ejecutar(command);

		return iGenerarAbonoRepository.generarAbono(command);
	}

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/ICalcularAbonoQueryService.java`

**Size**: 600 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyRequestCalcularAbono;
import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyResponseCalcularAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface ICalcularAbonoQueryService {
	
	ResponseMs<DinBodyResponseCalcularAbono> calcularAbono(RequestMs<DinBodyRequestCalcularAbono> command)
			throws AbstractMsExcepcion, IllegalAccessException;

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/IConsultarAbonoQueryService.java`

**Size**: 606 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyRequestConsultarAbono;
import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyResponseConsultarAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface IConsultarAbonoQueryService {

	ResponseMs<DinBodyResponseConsultarAbono> consultarAbono(RequestMs<DinBodyRequestConsultarAbono> command)
			throws AbstractMsExcepcion, IllegalAccessException;
}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/IGenerarAbonoQueryService.java`

**Size**: 590 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyResponseGenerarAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface IGenerarAbonoQueryService {

	ResponseMs<DinBodyResponseGenerarAbono> generarAbono(RequestMs<DinBodyRequestGenerarAbono> command)
			throws AbstractMsExcepcion, IllegalAccessException;
}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/rest/CalcularAbonoResource.java`

**Size**: 1,889 characters

```java
package ec.com.dinersclub.dddmodules.application.rest;

import javax.annotation.security.PermitAll;
import javax.inject.Inject;
import javax.ws.rs.Consumes;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.Produces;
import javax.ws.rs.core.MediaType;
import javax.ws.rs.core.Response;

import ec.com.dinersclub.dddmodules.application.cqrs.queries.ICalcularAbonoQueryService;
import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyRequestCalcularAbono;
import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyResponseCalcularAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLogger;
import io.opentelemetry.api.trace.SpanKind;
import io.opentelemetry.extension.annotations.WithSpan;

@Path("/productos/v1/tarjetas-credito/abonos-diferidos/total/calcula")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class CalcularAbonoResource {
	
	@Inject
	ICalcularAbonoQueryService iCalcularAbonoQueryService;

	@WithSpan(kind = SpanKind.SERVER)
	@POST
	@PermitAll
	@DinLogger
	public Response invocarAS400(RequestMs<DinBodyRequestCalcularAbono> query) {

		ResponseMs<DinBodyResponseCalcularAbono> response;
		Response respuesta;

		try {

			respuesta = Response.ok().entity(iCalcularAbonoQueryService.calcularAbono(query)).build();

		} catch (AbstractMsExcepcion ex) {
			response = new ResponseMs<>(query.getDinHeader(), ex.getDinError());
			respuesta = Response.status(ex.getCodigoHttp()).entity(response).build();

		} catch (Exception ex) {
			response = new ResponseMs<>(query.getDinHeader(), ExcepcionMs.procesar(ex));
			respuesta = Response.serverError().entity(response).build();
		}

		return respuesta;
	}
}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/rest/ConsultarAbonoResource.java`

**Size**: 1,898 characters

```java
package ec.com.dinersclub.dddmodules.application.rest;

import javax.annotation.security.PermitAll;
import javax.inject.Inject;
import javax.ws.rs.Consumes;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.Produces;
import javax.ws.rs.core.MediaType;
import javax.ws.rs.core.Response;

import ec.com.dinersclub.dddmodules.application.cqrs.queries.IConsultarAbonoQueryService;
import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyRequestConsultarAbono;
import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyResponseConsultarAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLogger;
import io.opentelemetry.api.trace.SpanKind;
import io.opentelemetry.extension.annotations.WithSpan;

@Path("/productos/v1/tarjetas-credito/abonos-diferidos/consulta")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class ConsultarAbonoResource {

	@Inject
	IConsultarAbonoQueryService iConsultarAbonoQueryService;

	@WithSpan(kind = SpanKind.SERVER)
	@POST
	@PermitAll
	@DinLogger
	public Response invocarAS400(RequestMs<DinBodyRequestConsultarAbono> query) {

		ResponseMs<DinBodyResponseConsultarAbono> response;
		Response respuesta;

		try {

			respuesta = Response.ok().entity(iConsultarAbonoQueryService.consultarAbono(query)).build();

		} catch (AbstractMsExcepcion ex) {
			response = new ResponseMs<>(query.getDinHeader(), ex.getDinError());
			respuesta = Response.status(ex.getCodigoHttp()).entity(response).build();

		} catch (Exception ex) {
			response = new ResponseMs<>(query.getDinHeader(), ExcepcionMs.procesar(ex));
			respuesta = Response.serverError().entity(response).build();
		}

		return respuesta;

	}
	
}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/rest/GenerarAbonoResource.java`

**Size**: 1,872 characters

```java
package ec.com.dinersclub.dddmodules.application.rest;

import javax.annotation.security.PermitAll;
import javax.inject.Inject;
import javax.ws.rs.Consumes;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.Produces;
import javax.ws.rs.core.MediaType;
import javax.ws.rs.core.Response;

import ec.com.dinersclub.dddmodules.application.cqrs.queries.IGenerarAbonoQueryService;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyResponseGenerarAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLogger;
import io.opentelemetry.api.trace.SpanKind;
import io.opentelemetry.extension.annotations.WithSpan;

@Path("/productos/v1/tarjetas-credito/abonos-diferidos/genera")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class GenerarAbonoResource {
	
	@Inject
	IGenerarAbonoQueryService iGenerarAbonoQueryService;

	@WithSpan(kind = SpanKind.SERVER)
	@POST
	@PermitAll
	@DinLogger
	public Response invocarAS400(RequestMs<DinBodyRequestGenerarAbono> query) {

		ResponseMs<DinBodyResponseGenerarAbono> response;
		Response respuesta;

		try {

			respuesta = Response.ok().entity(iGenerarAbonoQueryService.generarAbono(query)).build();

		} catch (AbstractMsExcepcion ex) {
			response = new ResponseMs<>(query.getDinHeader(), ex.getDinError());
			respuesta = Response.status(ex.getCodigoHttp()).entity(response).build();

		} catch (Exception ex) {
			response = new ResponseMs<>(query.getDinHeader(), ExcepcionMs.procesar(ex));
			respuesta = Response.serverError().entity(response).build();
		}

		return respuesta;

	}

}

```

---

File ends here
File starts here
### 📝 `application/src/main/resources/META-INF/openapi.json_`

**Size**: 13,843 characters

```text
{"swagger":"2.0","info":{"description":"This is a sample server Petstore server.  You can find out more about Swagger at [http://swagger.io](http://swagger.io) or on [irc.freenode.net, #swagger](http://swagger.io/irc/).  For this sample, you can use the api key `special-key` to test the authorization filters.","version":"1.0.5","title":"Swagger Petstore","termsOfService":"http://swagger.io/terms/","contact":{"email":"apiteam@swagger.io"},"license":{"name":"Apache 2.0","url":"http://www.apache.org/licenses/LICENSE-2.0.html"}},"host":"petstore.swagger.io","basePath":"/v2","tags":[{"name":"pet","description":"Everything about your Pets","externalDocs":{"description":"Find out more","url":"http://swagger.io"}},{"name":"store","description":"Access to Petstore orders"},{"name":"user","description":"Operations about user","externalDocs":{"description":"Find out more about our store","url":"http://swagger.io"}}],"schemes":["https","http"],"paths":{"/pet/{petId}/uploadImage":{"post":{"tags":["pet"],"summary":"uploads an image","description":"","operationId":"uploadFile","consumes":["multipart/form-data"],"produces":["application/json"],"parameters":[{"name":"petId","in":"path","description":"ID of pet to update","required":true,"type":"integer","format":"int64"},{"name":"additionalMetadata","in":"formData","description":"Additional data to pass to server","required":false,"type":"string"},{"name":"file","in":"formData","description":"file to upload","required":false,"type":"file"}],"responses":{"200":{"description":"successful operation","schema":{"$ref":"#/definitions/ApiResponse"}}},"security":[{"petstore_auth":["write:pets","read:pets"]}]}},"/pet":{"post":{"tags":["pet"],"summary":"Add a new pet to the store","description":"","operationId":"addPet","consumes":["application/json","application/xml"],"produces":["application/json","application/xml"],"parameters":[{"in":"body","name":"body","description":"Pet object that needs to be added to the store","required":true,"schema":{"$ref":"#/definitions/Pet"}}],"responses":{"405":{"description":"Invalid input"}},"security":[{"petstore_auth":["write:pets","read:pets"]}]},"put":{"tags":["pet"],"summary":"Update an existing pet","description":"","operationId":"updatePet","consumes":["application/json","application/xml"],"produces":["application/json","application/xml"],"parameters":[{"in":"body","name":"body","description":"Pet object that needs to be added to the store","required":true,"schema":{"$ref":"#/definitions/Pet"}}],"responses":{"400":{"description":"Invalid ID supplied"},"404":{"description":"Pet not found"},"405":{"description":"Validation exception"}},"security":[{"petstore_auth":["write:pets","read:pets"]}]}},"/pet/findByStatus":{"get":{"tags":["pet"],"summary":"Finds Pets by status","description":"Multiple status values can be provided with comma separated strings","operationId":"findPetsByStatus","produces":["application/json","application/xml"],"parameters":[{"name":"status","in":"query","description":"Status values that need to be considered for filter","required":true,"type":"array","items":{"type":"string","enum":["available","pending","sold"],"default":"available"},"collectionFormat":"multi"}],"responses":{"200":{"description":"successful operation","schema":{"type":"array","items":{"$ref":"#/definitions/Pet"}}},"400":{"description":"Invalid status value"}},"security":[{"petstore_auth":["write:pets","read:pets"]}]}},"/pet/findByTags":{"get":{"tags":["pet"],"summary":"Finds Pets by tags","description":"Multiple tags can be provided with comma separated strings. Use tag1, tag2, tag3 for testing.","operationId":"findPetsByTags","produces":["application/json","application/xml"],"parameters":[{"name":"tags","in":"query","description":"Tags to filter by","required":true,"type":"array","items":{"type":"string"},"collectionFormat":"multi"}],"responses":{"200":{"description":"successful operation","schema":{"type":"array","items":{"$ref":"#/definitions/Pet"}}},"400":{"description":"Invalid tag value"}},"security":[{"petstore_auth":["write:pets","read:pets"]}],"deprecated":true}},"/pet/{petId}":{"get":{"tags":["pet"],"summary":"Find pet by ID","description":"Returns a single pet","operationId":"getPetById","produces":["application/json","application/xml"],"parameters":[{"name":"petId","in":"path","description":"ID of pet to return","required":true,"type":"integer","format":"int64"}],"responses":{"200":{"description":"successful operation","schema":{"$ref":"#/definitions/Pet"}},"400":{"description":"Invalid ID supplied"},"404":{"description":"Pet not found"}},"security":[{"api_key":[]}]},"post":{"tags":["pet"],"summary":"Updates a pet in the store with form data","description":"","operationId":"updatePetWithForm","consumes":["application/x-www-form-urlencoded"],"produces":["application/json","application/xml"],"parameters":[{"name":"petId","in":"path","description":"ID of pet that needs to be updated","required":true,"type":"integer","format":"int64"},{"name":"name","in":"formData","description":"Updated name of the pet","required":false,"type":"string"},{"name":"status","in":"formData","description":"Updated status of the pet","required":false,"type":"string"}],"responses":{"405":{"description":"Invalid input"}},"security":[{"petstore_auth":["write:pets","read:pets"]}]},"delete":{"tags":["pet"],"summary":"Deletes a pet","description":"","operationId":"deletePet","produces":["application/json","application/xml"],"parameters":[{"name":"api_key","in":"header","required":false,"type":"string"},{"name":"petId","in":"path","description":"Pet id to delete","required":true,"type":"integer","format":"int64"}],"responses":{"400":{"description":"Invalid ID supplied"},"404":{"description":"Pet not found"}},"security":[{"petstore_auth":["write:pets","read:pets"]}]}},"/store/order":{"post":{"tags":["store"],"summary":"Place an order for a pet","description":"","operationId":"placeOrder","consumes":["application/json"],"produces":["application/json","application/xml"],"parameters":[{"in":"body","name":"body","description":"order placed for purchasing the pet","required":true,"schema":{"$ref":"#/definitions/Order"}}],"responses":{"200":{"description":"successful operation","schema":{"$ref":"#/definitions/Order"}},"400":{"description":"Invalid Order"}}}},"/store/order/{orderId}":{"get":{"tags":["store"],"summary":"Find purchase order by ID","description":"For valid response try integer IDs with value >= 1 and <= 10. Other values will generated exceptions","operationId":"getOrderById","produces":["application/json","application/xml"],"parameters":[{"name":"orderId","in":"path","description":"ID of pet that needs to be fetched","required":true,"type":"integer","maximum":10,"minimum":1,"format":"int64"}],"responses":{"200":{"description":"successful operation","schema":{"$ref":"#/definitions/Order"}},"400":{"description":"Invalid ID supplied"},"404":{"description":"Order not found"}}},"delete":{"tags":["store"],"summary":"Delete purchase order by ID","description":"For valid response try integer IDs with positive integer value. Negative or non-integer values will generate API errors","operationId":"deleteOrder","produces":["application/json","application/xml"],"parameters":[{"name":"orderId","in":"path","description":"ID of the order that needs to be deleted","required":true,"type":"integer","minimum":1,"format":"int64"}],"responses":{"400":{"description":"Invalid ID supplied"},"404":{"description":"Order not found"}}}},"/store/inventory":{"get":{"tags":["store"],"summary":"Returns pet inventories by status","description":"Returns a map of status codes to quantities","operationId":"getInventory","produces":["application/json"],"parameters":[],"responses":{"200":{"description":"successful operation","schema":{"type":"object","additionalProperties":{"type":"integer","format":"int32"}}}},"security":[{"api_key":[]}]}},"/user/createWithArray":{"post":{"tags":["user"],"summary":"Creates list of users with given input array","description":"","operationId":"createUsersWithArrayInput","consumes":["application/json"],"produces":["application/json","application/xml"],"parameters":[{"in":"body","name":"body","description":"List of user object","required":true,"schema":{"type":"array","items":{"$ref":"#/definitions/User"}}}],"responses":{"default":{"description":"successful operation"}}}},"/user/createWithList":{"post":{"tags":["user"],"summary":"Creates list of users with given input array","description":"","operationId":"createUsersWithListInput","consumes":["application/json"],"produces":["application/json","application/xml"],"parameters":[{"in":"body","name":"body","description":"List of user object","required":true,"schema":{"type":"array","items":{"$ref":"#/definitions/User"}}}],"responses":{"default":{"description":"successful operation"}}}},"/user/{username}":{"get":{"tags":["user"],"summary":"Get user by user name","description":"","operationId":"getUserByName","produces":["application/json","application/xml"],"parameters":[{"name":"username","in":"path","description":"The name that needs to be fetched. Use user1 for testing. ","required":true,"type":"string"}],"responses":{"200":{"description":"successful operation","schema":{"$ref":"#/definitions/User"}},"400":{"description":"Invalid username supplied"},"404":{"description":"User not found"}}},"put":{"tags":["user"],"summary":"Updated user","description":"This can only be done by the logged in user.","operationId":"updateUser","consumes":["application/json"],"produces":["application/json","application/xml"],"parameters":[{"name":"username","in":"path","description":"name that need to be updated","required":true,"type":"string"},{"in":"body","name":"body","description":"Updated user object","required":true,"schema":{"$ref":"#/definitions/User"}}],"responses":{"400":{"description":"Invalid user supplied"},"404":{"description":"User not found"}}},"delete":{"tags":["user"],"summary":"Delete user","description":"This can only be done by the logged in user.","operationId":"deleteUser","produces":["application/json","application/xml"],"parameters":[{"name":"username","in":"path","description":"The name that needs to be deleted","required":true,"type":"string"}],"responses":{"400":{"description":"Invalid username supplied"},"404":{"description":"User not found"}}}},"/user/login":{"get":{"tags":["user"],"summary":"Logs user into the system","description":"","operationId":"loginUser","produces":["application/json","application/xml"],"parameters":[{"name":"username","in":"query","description":"The user name for login","required":true,"type":"string"},{"name":"password","in":"query","description":"The password for login in clear text","required":true,"type":"string"}],"responses":{"200":{"description":"successful operation","headers":{"X-Expires-After":{"type":"string","format":"date-time","description":"date in UTC when token expires"},"X-Rate-Limit":{"type":"integer","format":"int32","description":"calls per hour allowed by the user"}},"schema":{"type":"string"}},"400":{"description":"Invalid username/password supplied"}}}},"/user/logout":{"get":{"tags":["user"],"summary":"Logs out current logged in user session","description":"","operationId":"logoutUser","produces":["application/json","application/xml"],"parameters":[],"responses":{"default":{"description":"successful operation"}}}},"/user":{"post":{"tags":["user"],"summary":"Create user","description":"This can only be done by the logged in user.","operationId":"createUser","consumes":["application/json"],"produces":["application/json","application/xml"],"parameters":[{"in":"body","name":"body","description":"Created user object","required":true,"schema":{"$ref":"#/definitions/User"}}],"responses":{"default":{"description":"successful operation"}}}}},"securityDefinitions":{"api_key":{"type":"apiKey","name":"api_key","in":"header"},"petstore_auth":{"type":"oauth2","authorizationUrl":"https://petstore.swagger.io/oauth/authorize","flow":"implicit","scopes":{"read:pets":"read your pets","write:pets":"modify pets in your account"}}},"definitions":{"ApiResponse":{"type":"object","properties":{"code":{"type":"integer","format":"int32"},"type":{"type":"string"},"message":{"type":"string"}}},"Category":{"type":"object","properties":{"id":{"type":"integer","format":"int64"},"name":{"type":"string"}},"xml":{"name":"Category"}},"Pet":{"type":"object","required":["name","photoUrls"],"properties":{"id":{"type":"integer","format":"int64"},"category":{"$ref":"#/definitions/Category"},"name":{"type":"string","example":"doggie"},"photoUrls":{"type":"array","xml":{"wrapped":true},"items":{"type":"string","xml":{"name":"photoUrl"}}},"tags":{"type":"array","xml":{"wrapped":true},"items":{"xml":{"name":"tag"},"$ref":"#/definitions/Tag"}},"status":{"type":"string","description":"pet status in the store","enum":["available","pending","sold"]}},"xml":{"name":"Pet"}},"Tag":{"type":"object","properties":{"id":{"type":"integer","format":"int64"},"name":{"type":"string"}},"xml":{"name":"Tag"}},"Order":{"type":"object","properties":{"id":{"type":"integer","format":"int64"},"petId":{"type":"integer","format":"int64"},"quantity":{"type":"integer","format":"int32"},"shipDate":{"type":"string","format":"date-time"},"status":{"type":"string","description":"Order Status","enum":["placed","approved","delivered"]},"complete":{"type":"boolean"}},"xml":{"name":"Order"}},"User":{"type":"object","properties":{"id":{"type":"integer","format":"int64"},"username":{"type":"string"},"firstName":{"type":"string"},"lastName":{"type":"string"},"email":{"type":"string"},"password":{"type":"string"},"phone":{"type":"string"},"userStatus":{"type":"integer","format":"int32","description":"User Status"}},"xml":{"name":"User"}}},"externalDocs":{"description":"Find out more about Swagger","url":"http://swagger.io"}}
```

---

File ends here
File starts here
### 📝 `application/src/main/resources/application-dev.properties`

**Size**: 940 characters

```text
# Configures the PORTs
quarkus.http.port=8080
quarkus.http.test-port=8883

# Configures the LOGGING
quarkus.log.console.enable=true
quarkus.log.level=INFO

# Configures the gRPC server.
quarkus.grpc.server.port=9000
quarkus.grpc.server.host=0.0.0.0
quarkus.grpc.server.enable-reflection-service=true

# Configures the OpenAPI Specification.
quarkus.swagger-ui.always-include=true
quarkus.swagger-ui.path=swagger
quarkus.swagger-ui.enable=true

mp.openapi.extensions.smallrye.info.title=API msd-pro-tar-dc-abonos-diferidos

mp.openapi.extensions.smallrye.info.version=1.0.0
mp.openapi.extensions.smallrye.info.description=Microservicio para la consulta de informaci&oacute;n de clientes

#local otel collector end point
quarkus.opentelemetry.tracer.exporter.otlp.endpoint=${OTEL_EXPORTER_OTLP_ENDPOINT}

# OTel Resource Attributes
quarkus.opentelemetry.tracer.resource-attributes=service.namespace=${OTEL_NAMESPACE},service.name=${APP_NAME}

```

---

File ends here
File starts here
### 📝 `application/src/test/java/ec/com/dinersclub/test/extensiones/Input.java`

**Size**: 1,048 characters

```java
/**
 * 
 */
package ec.com.dinersclub.test.extensiones;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;

/**
 * @author Gerson Mino
 *
 */
public class Input {

	private String nombreTest;

	private static final String JSONEXTENSION = ".json";
	private static final String PATH = "inputs/";

	private ClassLoader classLoader;

	/**
	 * Constructor
	 */
	public Input() {
		classLoader = getClass().getClassLoader();
	}

	/**
	 * Constructor
	 * 
	 * @param modulo
	 * @param programa
	 */
	public Input(String nombreTest) {
		this.nombreTest = nombreTest;
		classLoader = getClass().getClassLoader();
	}

	/**
	 * Obtiene json de entrada
	 * 
	 * @return
	 * @throws IOException
	 */
	public String obtenerJson() throws IOException {

		String fileName = PATH.concat(nombreTest).concat(JSONEXTENSION);

		File file = new File(classLoader.getResource(fileName).getFile());

		if (!file.exists()) {
			System.out.println("File not found : " + fileName);
		}
		return new String(Files.readAllBytes(file.toPath()));
	}

}

```

---

File ends here
File starts here
### 📝 `application/src/test/java/ec/com/dinersclub/test/extensiones/Output.java`

**Size**: 1,158 characters

```java
/**
 * 
 */
package ec.com.dinersclub.test.extensiones;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;

/**
 * @author Gerson Mino
 *
 */
public class Output {

	private String nombreTest;

	private static final String JSONEXTENSION = ".json";
	private static final String PATH = "outputs/";

	private ClassLoader classLoader;

	/**
	 * Constructor
	 */
	public Output() {
		classLoader = getClass().getClassLoader();
	}

	/**
	 * Constructor
	 * 
	 * @param nombreTest
	 */
	public Output(String nombreTest) {
		this.nombreTest = nombreTest;
		classLoader = getClass().getClassLoader();
	}

	/**
	 * Obtiene trama json de entrada basado en módulo y programa
	 * 
	 * @return
	 * @throws IOException
	 */
	public String obtenerJson() throws IOException {

		String fileName = PATH.concat(nombreTest).concat(JSONEXTENSION);
		return leerArchivo(fileName);
	}

	private String leerArchivo(String path) throws IOException {
		File file = new File(classLoader.getResource(path).getFile());

		if (!file.exists()) {
			System.out.println("File not found : " + path);
		}
		return new String(Files.readAllBytes(file.toPath()));
	}
}

```

---

File ends here
File starts here
### 📝 `application/src/test/resources/application.properties`

**Size**: 2,322 characters

```text
# Configures the PORTs
quarkus.http.port=8080
%dev.quarkus.http.port=8080
%test.quarkus.http.port=8080
quarkus.http.test-port=8880

# Configures the LOGGING
quarkus.log.console.enable=true
quarkus.log.level=INFO
%dev.quarkus.log.console.enable=true
%dev.quarkus.log.level=INFO
%test.quarkus.log.console.enable=true
%test.quarkus.log.level=INFO

# Configures the gRPC server.
quarkus.grpc.server.port=9000
quarkus.grpc.server.host=0.0.0.0
%dev.quarkus.grpc.server.port=9000
%dev.quarkus.grpc.server.host=0.0.0.0
%test.quarkus.grpc.server.port=9000
%test.quarkus.grpc.server.host=0.0.0.0

#Configures the gRPC client Tipos Certificados Bancarios.
#quarkus.grpc.clients.tipo-certificado.host=localhost
quarkus.grpc.clients.tipo-certificado.host=${APP_NAME}
quarkus.grpc.clients.tipo-certificado.port=9000
quarkus.grpc.server.enable-reflection-service=true
%dev.quarkus.grpc.clients.tipo-certificado.host=localhost
%dev.quarkus.grpc.clients.tipo-certificado.port=9000
%dev.quarkus.grpc.server.enable-reflection-service=true
%test.quarkus.grpc.clients.tipo-certificado.host=localhost
%test.quarkus.grpc.clients.tipo-certificado.port=9000
%test.quarkus.grpc.server.enable-reflection-service=true

# Configures the OpenAPI Specification.
quarkus.swagger-ui.always-include=true
quarkus.swagger-ui.path=swagger
quarkus.swagger-ui.enable=true

mp.openapi.extensions.smallrye.info.title=API msd-pro-tar-dc-abonos-diferidos
%dev.mp.openapi.extensions.smallrye.info.title=API msd-pro-tar-dc-abonos-diferidos Dev
%test.mp.openapi.extensions.smallrye.info.title=API msd-pro-tar-dc-abonos-diferidos Test

mp.openapi.extensions.smallrye.info.version=1.0.0
mp.openapi.extensions.smallrye.info.description=Just an example service
mp.openapi.extensions.smallrye.info.termsOfService=http://swagger.io/terms/
mp.openapi.extensions.smallrye.info.contact.email=apiteam@swagger.io
mp.openapi.extensions.smallrye.info.license.name=Apache 2.0
mp.openapi.extensions.smallrye.info.license.url=http://www.apache.org/licenses/LICENSE-2.0.html

#local otel collector end point
quarkus.opentelemetry.tracer.exporter.otlp.endpoint=http://otel-collector.dinersclub-opentelemetry.svc.cluster.local:4317

# OTel Resource Attributes
quarkus.opentelemetry.tracer.resource-attributes=service.namespace=diners-digital,service.name=msd-pro-tar-dc-abonos-diferidos

```

---

File ends here
File starts here
### 📝 `application/src/test/resources/inputs/CasoPruebaExito.json`

**Size**: 408 characters

```json
{"dinHeader":{"comandoRPG":"LIBDCDN","entrada":[0],"hostname":"myISeries","libraryList":"LIBOBJ,DVMCOMUN,QGPL","limpiarCache":"0","longitudPrograma":1,"longitudSalida":[18],"moduloRPG":"CLUPS003","programa":"CLUPS003","rutaPath":"/QSYS.LIB/LIBOBJ.LIB/CLUPS003.SRVPGM","salida":[0]},"dinBody":{"CLUPS003":{"Z0ENTDOCUMEN":{"Z0NUMDOCUMEN":"1801195759","Z0TIPOCLIENT":" ","Z0TIPODOCUME":"0","Z0CODIGOERR":" "}}}}
```

---

File ends here
File starts here
### 📝 `application/src/test/resources/outputs/Afcrm117Exito.json`

**Size**: 1,455 characters

```json
{
    "dinHeader": {
        "aplicacionId": "TCHNSY",
        "canalId": "IN",
        "sesionId": "16234741.21595947:B6AE4261BD4594A746DF1FF9CECF85A32BCADCA1",
        "dispositivo": "",
        "idioma": "",
        "portalId": "PBN",
        "uuid": "",
        "ip": "200.115.33.10",
        "horaTransaccion": "2022-10-25T14:49:54.126GMT",
        "llaveSimetrica": "",
        "usuario": "",
        "paginado": {
            "cantRegistros": 10,
            "numTotalPag": 1,
            "numPagActual": 1
        },
        "tags": [
            {
                "clave": "",
                "valor": ""
            }
        ]
    },
    "dinBody": {
        "listaCategorias": [
            {
                "codigoCategoria": "8",
                "descripcionCategoria": "INFORMÁTICA",
                "descripcionLargaCategoria": "",
                "linkImagen": "URL"
            },
            {
                "codigoCategoria": "14",
                "descripcionCategoria": "UNIVERSIDADES",
                "descripcionLargaCategoria": "Pago de pensiones con débito a la cuenta",
                "linkImagen": "/usrsftpmobile/ImagenSubCategoria/universidad.jpg"
            }
        ]
    },
    "dinError": {
        "tipo": "N",
        "fecha": "2022-10-25T14:49:54.126GMT",
        "origen": "Conector AS-400",
        "codigo": "0000",
        "codigoErrorProveedor": "",
        "mensaje": "OK",
        "detalle": "OK"
    }
}
```

---

File ends here
File starts here
### 📝 `domain/pom.xml`

**Size**: 589 characters

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
  <modelVersion>4.0.0</modelVersion>
  <groupId>ec.com.dinersclub.dddmodules.domain</groupId>
  <artifactId>domain</artifactId>
  
  <packaging>jar</packaging>
  
  <parent>
    <groupId>ec.com.dinersclub.dddmodules</groupId>
    <artifactId>msd-pro-tar-dc-abonos-diferidos</artifactId>
    <version>0.0.0</version>
    <relativePath>../pom.xml</relativePath>
  </parent>

</project>
```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/calcular/model/DiferidoAbonoCalcularRequest.java`

**Size**: 7,195 characters

```java
package ec.com.dinersclub.dddmodules.domain.calcular.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DiferidoAbonoCalcularRequest implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 7611015550883671196L;
	
	  private String numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private String nombreEstablecimiento;
	  private String numeroBoleta;
	  private String numeroRecap;
	  private String numeroVale;
	  private String fechaVale;
	  private String codigoAjuste;
	  private String montoAbono;
	  private String valorTotalDiferido;
	  private String saldoPendienteFecha;
	  private String valorCuota;
	  private String numeroCuotaPendiente;
	  private String numeroTotalCuotas;
	  private String codigoMoneda;
	  private String tipoDiferido;
	  private String codigoUnico;
	  private String saldoPendiente;
	  
	//Constructor_Vacio  
	public DiferidoAbonoCalcularRequest() {
		super();
	}
	
	//Constructor_Campos
	public DiferidoAbonoCalcularRequest(String numeroTarjetaDiferido, String codigoEstablecimiento,
			String nombreEstablecimiento, String numeroBoleta, String numeroRecap, String numeroVale, String fechaVale,
			String codigoAjuste, String montoAbono, String valorTotalDiferido, String saldoPendienteFecha,
			String valorCuota, String numeroCuotaPendiente, String numeroTotalCuotas, String codigoMoneda,
			String tipoDiferido, String codigoUnico, String saldoPendiente) {
		super();
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.montoAbono = montoAbono;
		this.valorTotalDiferido = valorTotalDiferido;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.valorCuota = valorCuota;
		this.numeroCuotaPendiente = numeroCuotaPendiente;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
	}

	/**
	 * @return the numeroTarjetaDiferido
	 */
	public String getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}

	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	public void setNumeroTarjetaDiferido(String numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}

	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}

	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}

	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}

	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}

	/**
	 * @return the numeroBoleta
	 */
	public String getNumeroBoleta() {
		return numeroBoleta;
	}

	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	public void setNumeroBoleta(String numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}

	/**
	 * @return the numeroRecap
	 */
	public String getNumeroRecap() {
		return numeroRecap;
	}

	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	public void setNumeroRecap(String numeroRecap) {
		this.numeroRecap = numeroRecap;
	}

	/**
	 * @return the numeroVale
	 */
	public String getNumeroVale() {
		return numeroVale;
	}

	/**
	 * @param numeroVale the numeroVale to set
	 */
	public void setNumeroVale(String numeroVale) {
		this.numeroVale = numeroVale;
	}

	/**
	 * @return the fechaVale
	 */
	public String getFechaVale() {
		return fechaVale;
	}

	/**
	 * @param fechaVale the fechaVale to set
	 */
	public void setFechaVale(String fechaVale) {
		this.fechaVale = fechaVale;
	}

	/**
	 * @return the codigoAjuste
	 */
	public String getCodigoAjuste() {
		return codigoAjuste;
	}

	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	public void setCodigoAjuste(String codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}

	/**
	 * @return the montoAbono
	 */
	public String getMontoAbono() {
		return montoAbono;
	}

	/**
	 * @param montoAbono the montoAbono to set
	 */
	public void setMontoAbono(String montoAbono) {
		this.montoAbono = montoAbono;
	}

	/**
	 * @return the valorTotalDiferido
	 */
	public String getValorTotalDiferido() {
		return valorTotalDiferido;
	}

	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	public void setValorTotalDiferido(String valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}

	/**
	 * @return the saldoPendienteFecha
	 */
	public String getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}

	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	public void setSaldoPendienteFecha(String saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}

	/**
	 * @return the valorCuota
	 */
	public String getValorCuota() {
		return valorCuota;
	}

	/**
	 * @param valorCuota the valorCuota to set
	 */
	public void setValorCuota(String valorCuota) {
		this.valorCuota = valorCuota;
	}

	/**
	 * @return the numeroCuotaPendiente
	 */
	public String getNumeroCuotaPendiente() {
		return numeroCuotaPendiente;
	}

	/**
	 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
	 */
	public void setNumeroCuotaPendiente(String numeroCuotaPendiente) {
		this.numeroCuotaPendiente = numeroCuotaPendiente;
	}

	/**
	 * @return the numeroTotalCuotas
	 */
	public String getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}

	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	public void setNumeroTotalCuotas(String numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}

	/**
	 * @return the codigoMoneda
	 */
	public String getCodigoMoneda() {
		return codigoMoneda;
	}

	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	public void setCodigoMoneda(String codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}

	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}

	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}

	/**
	 * @return the codigoUnico
	 */
	public String getCodigoUnico() {
		return codigoUnico;
	}

	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	public void setCodigoUnico(String codigoUnico) {
		this.codigoUnico = codigoUnico;
	}

	/**
	 * @return the saldoPendiente
	 */
	public String getSaldoPendiente() {
		return saldoPendiente;
	}

	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	public void setSaldoPendiente(String saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/calcular/model/DiferidoAbonoCalcularResponse.java`

**Size**: 7,970 characters

```java
package ec.com.dinersclub.dddmodules.domain.calcular.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DiferidoAbonoCalcularResponse implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1524685828935111884L;
	
	  private String numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private String nombreEstablecimiento;
	  private String numeroBoleta;
	  private String numeroRecap;
	  private String numeroVale;
	  private String fechaVale;
	  private String codigoAjuste;
	  private String montoAbono;
	  private String valorTotalDiferido;
	  private String saldoPendienteFecha;
	  private String valorCuota;
	  private String numeroCuotaPendiente;
	  private String numeroTotalCuotas;
	  private String codigoMoneda;
	  private String tipoDiferido;
	  private String codigoUnico;
	  private String saldoPendiente;
	  private String saldoPendienteAbono;
	  private String valorCuotaAbono;
	  
	//Constructor_Vacio
	public DiferidoAbonoCalcularResponse() {
		super();
	}
	
	//Constructor_Campos
	public DiferidoAbonoCalcularResponse(String numeroTarjetaDiferido, String codigoEstablecimiento,
			String nombreEstablecimiento, String numeroBoleta, String numeroRecap, String numeroVale, String fechaVale,
			String codigoAjuste, String montoAbono, String valorTotalDiferido, String saldoPendienteFecha,
			String valorCuota, String numeroCuotaPendiente, String numeroTotalCuotas, String codigoMoneda,
			String tipoDiferido, String codigoUnico, String saldoPendiente, String saldoPendienteAbono,
			String valorCuotaAbono) {
		super();
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.montoAbono = montoAbono;
		this.valorTotalDiferido = valorTotalDiferido;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.valorCuota = valorCuota;
		this.numeroCuotaPendiente = numeroCuotaPendiente;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
		this.saldoPendienteAbono = saldoPendienteAbono;
		this.valorCuotaAbono = valorCuotaAbono;
	}
	/**
	 * @return the numeroTarjetaDiferido
	 */
	public String getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}
	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	public void setNumeroTarjetaDiferido(String numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}
	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}
	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}
	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}
	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}
	/**
	 * @return the numeroBoleta
	 */
	public String getNumeroBoleta() {
		return numeroBoleta;
	}
	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	public void setNumeroBoleta(String numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}
	/**
	 * @return the numeroRecap
	 */
	public String getNumeroRecap() {
		return numeroRecap;
	}
	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	public void setNumeroRecap(String numeroRecap) {
		this.numeroRecap = numeroRecap;
	}
	/**
	 * @return the numeroVale
	 */
	public String getNumeroVale() {
		return numeroVale;
	}
	/**
	 * @param numeroVale the numeroVale to set
	 */
	public void setNumeroVale(String numeroVale) {
		this.numeroVale = numeroVale;
	}
	/**
	 * @return the fechaVale
	 */
	public String getFechaVale() {
		return fechaVale;
	}
	/**
	 * @param fechaVale the fechaVale to set
	 */
	public void setFechaVale(String fechaVale) {
		this.fechaVale = fechaVale;
	}
	/**
	 * @return the codigoAjuste
	 */
	public String getCodigoAjuste() {
		return codigoAjuste;
	}
	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	public void setCodigoAjuste(String codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}
	/**
	 * @return the montoAbono
	 */
	public String getMontoAbono() {
		return montoAbono;
	}
	/**
	 * @param montoAbono the montoAbono to set
	 */
	public void setMontoAbono(String montoAbono) {
		this.montoAbono = montoAbono;
	}
	/**
	 * @return the valorTotalDiferido
	 */
	public String getValorTotalDiferido() {
		return valorTotalDiferido;
	}
	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	public void setValorTotalDiferido(String valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}
	/**
	 * @return the saldoPendienteFecha
	 */
	public String getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}
	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	public void setSaldoPendienteFecha(String saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}
	/**
	 * @return the valorCuota
	 */
	public String getValorCuota() {
		return valorCuota;
	}
	/**
	 * @param valorCuota the valorCuota to set
	 */
	public void setValorCuota(String valorCuota) {
		this.valorCuota = valorCuota;
	}
	/**
	 * @return the numeroCuotaPendiente
	 */
	public String getNumeroCuotaPendiente() {
		return numeroCuotaPendiente;
	}
	/**
	 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
	 */
	public void setNumeroCuotaPendiente(String numeroCuotaPendiente) {
		this.numeroCuotaPendiente = numeroCuotaPendiente;
	}
	/**
	 * @return the numeroTotalCuotas
	 */
	public String getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}
	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	public void setNumeroTotalCuotas(String numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}
	/**
	 * @return the codigoMoneda
	 */
	public String getCodigoMoneda() {
		return codigoMoneda;
	}
	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	public void setCodigoMoneda(String codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}
	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}
	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}
	/**
	 * @return the codigoUnico
	 */
	public String getCodigoUnico() {
		return codigoUnico;
	}
	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	public void setCodigoUnico(String codigoUnico) {
		this.codigoUnico = codigoUnico;
	}
	/**
	 * @return the saldoPendiente
	 */
	public String getSaldoPendiente() {
		return saldoPendiente;
	}
	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	public void setSaldoPendiente(String saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}
	/**
	 * @return the saldoPendienteAbono
	 */
	public String getSaldoPendienteAbono() {
		return saldoPendienteAbono;
	}
	/**
	 * @param saldoPendienteAbono the saldoPendienteAbono to set
	 */
	public void setSaldoPendienteAbono(String saldoPendienteAbono) {
		this.saldoPendienteAbono = saldoPendienteAbono;
	}
	/**
	 * @return the valorCuotaAbono
	 */
	public String getValorCuotaAbono() {
		return valorCuotaAbono;
	}
	/**
	 * @param valorCuotaAbono the valorCuotaAbono to set
	 */
	public void setValorCuotaAbono(String valorCuotaAbono) {
		this.valorCuotaAbono = valorCuotaAbono;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/calcular/model/DinBodyRequestCalcularAbono.java`

**Size**: 4,421 characters

```java
package ec.com.dinersclub.dddmodules.domain.calcular.model;

import java.io.Serializable;
import java.util.List;

import ec.com.dinersclub.validador.anotacion.NotNullValidator;
import ec.com.dinersclub.validador.order.Level1;
import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyRequestCalcularAbono implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -8037538290158626789L;
	
	@NotNullValidator(message = "El valor del campo entidad es requerido.", code = "0002", groups = Level1.class)
	 private String entidad;
	
	@NotNullValidator(message = "El valor del campo marca es requerido.", code = "0002", groups = Level1.class)
	 private String marca;
	
	@NotNullValidator(message = "El valor del campo tipoTarjeta es requerido.", code = "0002", groups = Level1.class)
	 private String tipoTarjeta;
	
	@NotNullValidator(message = "El valor del campo numeroTarjeta es requerido.", code = "0002", groups = Level1.class)
	 private String numeroTarjeta;
	
	@NotNullValidator(message = "El valor del campo numeroIdentificacion es requerido.", code = "0002", groups = Level1.class)
	 private String numeroIdentificacion;
	
	@NotNullValidator(message = "El valor del campo usuarioGenerico es requerido.", code = "0002", groups = Level1.class)
	 private String usuarioGenerico;
	
	 private String usuarioBiometrico;
	
	 private List<DiferidoAbonoCalcularRequest> listaDiferidosCalcularAbonos;
	
	 //Constrcutor_Vacio
	 public DinBodyRequestCalcularAbono() {
		super();
	}
	
	 //Constructor_Campos
	 public DinBodyRequestCalcularAbono(String entidad, String marca, String tipoTarjeta, String numeroTarjeta,
			String numeroIdentificacion, String usuarioGenerico, String usuarioBiometrico, List<DiferidoAbonoCalcularRequest> listaDiferidosCalcularAbonos) {
		super();
		this.entidad = entidad;
		this.marca = marca;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjeta = numeroTarjeta;
		this.numeroIdentificacion = numeroIdentificacion;
		this.usuarioGenerico = usuarioGenerico;
		this.usuarioBiometrico = usuarioBiometrico;
		this.listaDiferidosCalcularAbonos = listaDiferidosCalcularAbonos;
	}

	/**
	 * @return the entidad
	 */
	public String getEntidad() {
		return entidad;
	}

	/**
	 * @param entidad the entidad to set
	 */
	public void setEntidad(String entidad) {
		this.entidad = entidad;
	}

	/**
	 * @return the marca
	 */
	public String getMarca() {
		return marca;
	}

	/**
	 * @param marca the marca to set
	 */
	public void setMarca(String marca) {
		this.marca = marca;
	}

	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}

	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}

	/**
	 * @return the numeroTarjeta
	 */
	public String getNumeroTarjeta() {
		return numeroTarjeta;
	}

	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	public void setNumeroTarjeta(String numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}

	/**
	 * @return the numeroIdentificacion
	 */
	public String getNumeroIdentificacion() {
		return numeroIdentificacion;
	}

	/**
	 * @param numeroIdentificacion the numeroIdentificacion to set
	 */
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}
	
	/**
	 * @return the usuarioGenerico
	 */
	public String getUsuarioGenerico() {
		return usuarioGenerico;
	}

	/**
	 * @param usuarioGenerico the usuarioGenerico to set
	 */
	public void setUsuarioGenerico(String usuarioGenerico) {
		this.usuarioGenerico = usuarioGenerico;
	}

	/**
	 * @return the usuarioBiometrico
	 */
	public String getUsuarioBiometrico() {
		return usuarioBiometrico;
	}

	/**
	 * @param usuarioBiometrico the usuarioBiometrico to set
	 */
	public void setUsuarioBiometrico(String usuarioBiometrico) {
		this.usuarioBiometrico = usuarioBiometrico;
	}

	/**
	 * @return the listaDiferidosCalcularAbonos
	 */
	public List<DiferidoAbonoCalcularRequest> getListaDiferidosCalcularAbonos() {
		return listaDiferidosCalcularAbonos;
	}

	/**
	 * @param listaDiferidosCalcularAbonos the listaDiferidosCalcularAbonos to set
	 */
	public void setListaDiferidosCalcularAbonos(List<DiferidoAbonoCalcularRequest> listaDiferidosCalcularAbonos) {
		this.listaDiferidosCalcularAbonos = listaDiferidosCalcularAbonos;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/calcular/model/DinBodyResponseCalcularAbono.java`

**Size**: 1,171 characters

```java
package ec.com.dinersclub.dddmodules.domain.calcular.model;

import java.io.Serializable;
import java.util.List;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseCalcularAbono implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1771654730845230182L;
	
	private List<DiferidoAbonoCalcularResponse> listaDiferidosCalcularAbonos;

	//Constructor_Vacio
	public DinBodyResponseCalcularAbono() {
		super();
	}

	//Constructor_Campos
	public DinBodyResponseCalcularAbono(List<DiferidoAbonoCalcularResponse> listaDiferidosCalcularAbonos) {
		super();
		this.listaDiferidosCalcularAbonos = listaDiferidosCalcularAbonos;
	}

	/**
	 * @return the listaDiferidosCalcularAbonos
	 */
	public List<DiferidoAbonoCalcularResponse> getListaDiferidosCalcularAbonos() {
		return listaDiferidosCalcularAbonos;
	}

	/**
	 * @param listaDiferidosCalcularAbonos the listaDiferidosCalcularAbonos to set
	 */
	public void setListaDiferidosCalcularAbonos(List<DiferidoAbonoCalcularResponse> listaDiferidosCalcularAbonos) {
		this.listaDiferidosCalcularAbonos = listaDiferidosCalcularAbonos;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultar/model/DiferidoAbonoConsultarResponse.java`

**Size**: 8,716 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultar.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DiferidoAbonoConsultarResponse implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -8166882846336491147L;
	
	  private String nombreProducto;
	  private String tipoTarjeta;
	  private String numeroTarjeta;
	  private String numeroTarjetaBandera;
	  private String nombreTarjeta;
	  private String nombreEstablecimiento;
	  private String valorTotalDiferido;
	  private String numeroCuotasPendientes;
	  private String numeroTotalCuotas;
	  private String valorCuota;
	  private String saldoPendienteFecha;
	  private String numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private String numeroBoleta;
	  private String numeroRecap;
	  private String numeroVale;
	  private String fechaVale;
	  private String codigoAjuste;
	  private String codigoMoneda;
	  private String tipoDiferido;
	  private String codigoUnico;
	  private String saldoPendiente;
	  
	//Constructor_Vacio
	public DiferidoAbonoConsultarResponse() {
		super();
	}
		
	//Constructor_Campos
	public DiferidoAbonoConsultarResponse(String nombreProducto, String tipoTarjeta, String numeroTarjeta,
			String numeroTarjetaBandera, String nombreTarjeta, String nombreEstablecimiento, String valorTotalDiferido,
			String numeroCuotasPendientes, String numeroTotalCuotas, String valorCuota, String saldoPendienteFecha,
			String numeroTarjetaDiferido, String codigoEstablecimiento, String numeroBoleta, String numeroRecap,
			String numeroVale, String fechaVale, String codigoAjuste, String codigoMoneda, String tipoDiferido,
			String codigoUnico, String saldoPendiente) {
		super();
		this.nombreProducto = nombreProducto;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjeta = numeroTarjeta;
		this.numeroTarjetaBandera = numeroTarjetaBandera;
		this.nombreTarjeta = nombreTarjeta;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.valorTotalDiferido = valorTotalDiferido;
		this.numeroCuotasPendientes = numeroCuotasPendientes;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.valorCuota = valorCuota;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
	}
	/**
	 * @return the nombreProducto
	 */
	public String getNombreProducto() {
		return nombreProducto;
	}
	/**
	 * @param nombreProducto the nombreProducto to set
	 */
	public void setNombreProducto(String nombreProducto) {
		this.nombreProducto = nombreProducto;
	}
	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}
	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}
	/**
	 * @return the numeroTarjeta
	 */
	public String getNumeroTarjeta() {
		return numeroTarjeta;
	}
	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	public void setNumeroTarjeta(String numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}
	/**
	 * @return the numeroTarjetaBandera
	 */
	public String getNumeroTarjetaBandera() {
		return numeroTarjetaBandera;
	}
	/**
	 * @param numeroTarjetaBandera the numeroTarjetaBandera to set
	 */
	public void setNumeroTarjetaBandera(String numeroTarjetaBandera) {
		this.numeroTarjetaBandera = numeroTarjetaBandera;
	}
	/**
	 * @return the nombreTarjeta
	 */
	public String getNombreTarjeta() {
		return nombreTarjeta;
	}
	/**
	 * @param nombreTarjeta the nombreTarjeta to set
	 */
	public void setNombreTarjeta(String nombreTarjeta) {
		this.nombreTarjeta = nombreTarjeta;
	}
	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}
	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}
	/**
	 * @return the valorTotalDiferido
	 */
	public String getValorTotalDiferido() {
		return valorTotalDiferido;
	}
	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	public void setValorTotalDiferido(String valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}
	/**
	 * @return the numeroCuotasPendientes
	 */
	public String getNumeroCuotasPendientes() {
		return numeroCuotasPendientes;
	}
	/**
	 * @param numeroCuotasPendientes the numeroCuotasPendientes to set
	 */
	public void setNumeroCuotasPendientes(String numeroCuotasPendientes) {
		this.numeroCuotasPendientes = numeroCuotasPendientes;
	}
	/**
	 * @return the numeroTotalCuotas
	 */
	public String getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}
	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	public void setNumeroTotalCuotas(String numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}
	/**
	 * @return the valorCuota
	 */
	public String getValorCuota() {
		return valorCuota;
	}
	/**
	 * @param valorCuota the valorCuota to set
	 */
	public void setValorCuota(String valorCuota) {
		this.valorCuota = valorCuota;
	}
	/**
	 * @return the saldoPendienteFecha
	 */
	public String getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}
	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	public void setSaldoPendienteFecha(String saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}
	/**
	 * @return the numeroTarjetaDiferido
	 */
	public String getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}
	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	public void setNumeroTarjetaDiferido(String numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}
	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}
	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}
	/**
	 * @return the numeroBoleta
	 */
	public String getNumeroBoleta() {
		return numeroBoleta;
	}
	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	public void setNumeroBoleta(String numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}
	/**
	 * @return the numeroRecap
	 */
	public String getNumeroRecap() {
		return numeroRecap;
	}
	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	public void setNumeroRecap(String numeroRecap) {
		this.numeroRecap = numeroRecap;
	}
	/**
	 * @return the numeroVale
	 */
	public String getNumeroVale() {
		return numeroVale;
	}
	/**
	 * @param numeroVale the numeroVale to set
	 */
	public void setNumeroVale(String numeroVale) {
		this.numeroVale = numeroVale;
	}
	/**
	 * @return the fechaVale
	 */
	public String getFechaVale() {
		return fechaVale;
	}
	/**
	 * @param fechaVale the fechaVale to set
	 */
	public void setFechaVale(String fechaVale) {
		this.fechaVale = fechaVale;
	}
	/**
	 * @return the codigoAjuste
	 */
	public String getCodigoAjuste() {
		return codigoAjuste;
	}
	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	public void setCodigoAjuste(String codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}
	/**
	 * @return the codigoMoneda
	 */
	public String getCodigoMoneda() {
		return codigoMoneda;
	}
	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	public void setCodigoMoneda(String codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}
	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}
	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}
	/**
	 * @return the codigoUnico
	 */
	public String getCodigoUnico() {
		return codigoUnico;
	}
	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	public void setCodigoUnico(String codigoUnico) {
		this.codigoUnico = codigoUnico;
	}
	/**
	 * @return the saldoPendiente
	 */
	public String getSaldoPendiente() {
		return saldoPendiente;
	}
	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	public void setSaldoPendiente(String saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultar/model/DinBodyRequestConsultarAbono.java`

**Size**: 3,258 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultar.model;

import java.io.Serializable;

import javax.validation.GroupSequence;

import ec.com.dinersclub.validador.anotacion.NotNullValidator;
import ec.com.dinersclub.validador.order.Level1;
import ec.com.dinersclub.validador.order.Level2;
import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
@GroupSequence({ DinBodyRequestConsultarAbono.class, Level1.class, Level2.class })
public class DinBodyRequestConsultarAbono implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 6149819179196872521L;

	@NotNullValidator(message = "El valor del campo entidad es requerido.", code = "0002", groups = Level1.class)
	private String entidad;
	
	@NotNullValidator(message = "El valor del campo marca es requerido.", code = "0002", groups = Level1.class)
	private String marca;
	
	@NotNullValidator(message = "El valor del campo tipoTarjeta es requerido.", code = "0002", groups = Level1.class)
	private String tipoTarjeta;
	
	@NotNullValidator(message = "El valor del campo numeroTarjeta es requerido.", code = "0002", groups = Level1.class)
	private String numeroTarjeta;
	
	@NotNullValidator(message = "El valor del campo numeroIdentificacion es requerido.", code = "0002", groups = Level1.class)
	private String numeroIdentificacion;
	
	private String filtroBusqueda;
	
	//Constructor_Vacio
	public DinBodyRequestConsultarAbono() {
		super();
	}

	//Constrcutor_Campos
	public DinBodyRequestConsultarAbono(String entidad, String marca, String tipoTarjeta, String numeroTarjeta,
			String numeroIdentificacion, String filtroBusqueda) {
		super();
		this.entidad = entidad;
		this.marca = marca;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjeta = numeroTarjeta;
		this.numeroIdentificacion = numeroIdentificacion;
		this.filtroBusqueda = filtroBusqueda;
	}

	/**
	 * @return the entidad
	 */
	public String getEntidad() {
		return entidad;
	}

	/**
	 * @param entidad the entidad to set
	 */
	public void setEntidad(String entidad) {
		this.entidad = entidad;
	}

	/**
	 * @return the marca
	 */
	public String getMarca() {
		return marca;
	}

	/**
	 * @param marca the marca to set
	 */
	public void setMarca(String marca) {
		this.marca = marca;
	}

	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}

	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}

	/**
	 * @return the numeroTarjeta
	 */
	public String getNumeroTarjeta() {
		return numeroTarjeta;
	}

	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	public void setNumeroTarjeta(String numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}

	/**
	 * @return the numeroIdentificacion
	 */
	public String getNumeroIdentificacion() {
		return numeroIdentificacion;
	}

	/**
	 * @param numeroIdentificacion the numeroIdentificacion to set
	 */
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}

	public String getFiltroBusqueda() {
		return filtroBusqueda;
	}

	public void setFiltroBusqueda(String filtroBusqueda) {
		this.filtroBusqueda = filtroBusqueda;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultar/model/DinBodyResponseConsultarAbono.java`

**Size**: 1,759 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultar.model;

import java.io.Serializable;
import java.util.List;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseConsultarAbono implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1355450263413962175L;
	
	private String usuarioGenerico;
	private String urlImagen;
	private  List<DiferidoAbonoConsultarResponse> listaDiferidosAbonar;
	 
	//Constructor_Vacio 
	public DinBodyResponseConsultarAbono() {
		super();
	}
	
	//Constructor_Campos
	public DinBodyResponseConsultarAbono(String usuarioGenerico, String urlImagen,
			List<DiferidoAbonoConsultarResponse> listaDiferidosAbonar) {
		super();
		this.usuarioGenerico = usuarioGenerico;
		this.urlImagen = urlImagen;
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}

	/**
	 * @return the usuarioGenerico
	 */
	public String getUsuarioGenerico() {
		return usuarioGenerico;
	}

	/**
	 * @param usuarioGenerico the usuarioGenerico to set
	 */
	public void setUsuarioGenerico(String usuarioGenerico) {
		this.usuarioGenerico = usuarioGenerico;
	}

	/**
	 * @return the urlImagen
	 */
	public String getUrlImagen() {
		return urlImagen;
	}

	/**
	 * @param urlImagen the urlImagen to set
	 */
	public void setUrlImagen(String urlImagen) {
		this.urlImagen = urlImagen;
	}

	/**
	 * @return the listaDiferidosAbonar
	 */
	public List<DiferidoAbonoConsultarResponse> getListaDiferidosAbonar() {
		return listaDiferidosAbonar;
	}

	/**
	 * @param listaDiferidosAbonar the listaDiferidosAbonar to set
	 */
	public void setListaDiferidosAbonar(List<DiferidoAbonoConsultarResponse> listaDiferidosAbonar) {
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/generar/model/DiferidoAbonoGenerarRequest.java`

**Size**: 8,459 characters

```java
package ec.com.dinersclub.dddmodules.domain.generar.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DiferidoAbonoGenerarRequest implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -6886582408322450440L;
	
	  private String numeroTarjetaDiferido;
	  private String numeroTarjetaEnmascarada;
	  private String codigoEstablecimiento;
	  private String nombreEstablecimiento;
	  private String numeroBoleta;
	  private String numeroRecap;
	  private String numeroVale;
	  private String fechaVale;
	  private String codigoAjuste;
	  private String montoAbono;
	  private String valorTotalDiferido;
	  private String saldoPendienteFecha;
	  private String valorCuota;
	  private String numeroCuotaPendiente;
	  private String numeroTotalCuotas;
	  private String codigoMoneda;
	  private String tipoDiferido;
	  private String codigoUnico;
	  private String saldoPendiente;
	  private String saldoPendienteAbono;
	  private String valorCuotaAbono;
	  
	//Constructor_Vacio  
	public DiferidoAbonoGenerarRequest() {
		super();
	}
	
	//Constructor_Campos
	public DiferidoAbonoGenerarRequest(String numeroTarjetaDiferido, String numeroTarjetaEnmascarada,
			String codigoEstablecimiento, String nombreEstablecimiento, String numeroBoleta, String numeroRecap,
			String numeroVale, String fechaVale, String codigoAjuste, String montoAbono, String valorTotalDiferido,
			String saldoPendienteFecha, String valorCuota, String numeroCuotaPendiente, String numeroTotalCuotas,
			String codigoMoneda, String tipoDiferido, String codigoUnico, String saldoPendiente,
			String saldoPendienteAbono, String valorCuotaAbono) {
		super();
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.numeroTarjetaEnmascarada = numeroTarjetaEnmascarada;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.montoAbono = montoAbono;
		this.valorTotalDiferido = valorTotalDiferido;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.valorCuota = valorCuota;
		this.numeroCuotaPendiente = numeroCuotaPendiente;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
		this.saldoPendienteAbono = saldoPendienteAbono;
		this.valorCuotaAbono = valorCuotaAbono;
	}
	/**
	 * @return the numeroTarjetaDiferido
	 */
	public String getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}
	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	public void setNumeroTarjetaDiferido(String numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}
	/**
	 * @return the numeroTarjetaEnmascarada
	 */
	public String getNumeroTarjetaEnmascarada() {
		return numeroTarjetaEnmascarada;
	}
	/**
	 * @param numeroTarjetaEnmascarada the numeroTarjetaEnmascarada to set
	 */
	public void setNumeroTarjetaEnmascarada(String numeroTarjetaEnmascarada) {
		this.numeroTarjetaEnmascarada = numeroTarjetaEnmascarada;
	}
	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}
	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}
	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}
	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}
	/**
	 * @return the numeroBoleta
	 */
	public String getNumeroBoleta() {
		return numeroBoleta;
	}
	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	public void setNumeroBoleta(String numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}
	/**
	 * @return the numeroRecap
	 */
	public String getNumeroRecap() {
		return numeroRecap;
	}
	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	public void setNumeroRecap(String numeroRecap) {
		this.numeroRecap = numeroRecap;
	}
	/**
	 * @return the numeroVale
	 */
	public String getNumeroVale() {
		return numeroVale;
	}
	/**
	 * @param numeroVale the numeroVale to set
	 */
	public void setNumeroVale(String numeroVale) {
		this.numeroVale = numeroVale;
	}
	/**
	 * @return the fechaVale
	 */
	public String getFechaVale() {
		return fechaVale;
	}
	/**
	 * @param fechaVale the fechaVale to set
	 */
	public void setFechaVale(String fechaVale) {
		this.fechaVale = fechaVale;
	}
	/**
	 * @return the codigoAjuste
	 */
	public String getCodigoAjuste() {
		return codigoAjuste;
	}
	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	public void setCodigoAjuste(String codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}
	/**
	 * @return the montoAbono
	 */
	public String getMontoAbono() {
		return montoAbono;
	}
	/**
	 * @param montoAbono the montoAbono to set
	 */
	public void setMontoAbono(String montoAbono) {
		this.montoAbono = montoAbono;
	}
	/**
	 * @return the valorTotalDiferido
	 */
	public String getValorTotalDiferido() {
		return valorTotalDiferido;
	}
	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	public void setValorTotalDiferido(String valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}
	/**
	 * @return the saldoPendienteFecha
	 */
	public String getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}
	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	public void setSaldoPendienteFecha(String saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}
	/**
	 * @return the valorCuota
	 */
	public String getValorCuota() {
		return valorCuota;
	}
	/**
	 * @param valorCuota the valorCuota to set
	 */
	public void setValorCuota(String valorCuota) {
		this.valorCuota = valorCuota;
	}
	/**
	 * @return the numeroCuotaPendiente
	 */
	public String getNumeroCuotaPendiente() {
		return numeroCuotaPendiente;
	}
	/**
	 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
	 */
	public void setNumeroCuotaPendiente(String numeroCuotaPendiente) {
		this.numeroCuotaPendiente = numeroCuotaPendiente;
	}
	/**
	 * @return the numeroTotalCuotas
	 */
	public String getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}
	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	public void setNumeroTotalCuotas(String numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}
	/**
	 * @return the codigoMoneda
	 */
	public String getCodigoMoneda() {
		return codigoMoneda;
	}
	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	public void setCodigoMoneda(String codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}
	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}
	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}
	/**
	 * @return the codigoUnico
	 */
	public String getCodigoUnico() {
		return codigoUnico;
	}
	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	public void setCodigoUnico(String codigoUnico) {
		this.codigoUnico = codigoUnico;
	}
	/**
	 * @return the saldoPendiente
	 */
	public String getSaldoPendiente() {
		return saldoPendiente;
	}
	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	public void setSaldoPendiente(String saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}
	/**
	 * @return the saldoPendienteAbono
	 */
	public String getSaldoPendienteAbono() {
		return saldoPendienteAbono;
	}
	/**
	 * @param saldoPendienteAbono the saldoPendienteAbono to set
	 */
	public void setSaldoPendienteAbono(String saldoPendienteAbono) {
		this.saldoPendienteAbono = saldoPendienteAbono;
	}
	/**
	 * @return the valorCuotaAbono
	 */
	public String getValorCuotaAbono() {
		return valorCuotaAbono;
	}
	/**
	 * @param valorCuotaAbono the valorCuotaAbono to set
	 */
	public void setValorCuotaAbono(String valorCuotaAbono) {
		this.valorCuotaAbono = valorCuotaAbono;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/generar/model/DiferidoAbonoGenerarResponse.java`

**Size**: 7,966 characters

```java
package ec.com.dinersclub.dddmodules.domain.generar.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DiferidoAbonoGenerarResponse implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -5680676128281037675L;
	
	  private String numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private String nombreEstablecimiento;
	  private String numeroBoleta;
	  private String numeroRecap;
	  private String numeroVale;
	  private String fechaVale;
	  private String codigoAjuste;
	  private String montoAbono;
	  private String valorTotalDiferido;
	  private String saldoPendienteFecha;
	  private String valorCuota;
	  private String numeroCuotaPendiente;
	  private String numeroTotalCuotas;
	  private String codigoMoneda;
	  private String tipoDiferido;
	  private String codigoUnico;
	  private String saldoPendiente;
	  private String saldoPendienteAbono;
	  private String valorCuotaAbono;
	  
	//Constructor_Vacio
	public DiferidoAbonoGenerarResponse() {
		super();
	}
	
	//Constructor_Campos
	public DiferidoAbonoGenerarResponse(String numeroTarjetaDiferido, String codigoEstablecimiento,
			String nombreEstablecimiento, String numeroBoleta, String numeroRecap, String numeroVale, String fechaVale,
			String codigoAjuste, String montoAbono, String valorTotalDiferido, String saldoPendienteFecha,
			String valorCuota, String numeroCuotaPendiente, String numeroTotalCuotas, String codigoMoneda,
			String tipoDiferido, String codigoUnico, String saldoPendiente, String saldoPendienteAbono,
			String valorCuotaAbono) {
		super();
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.montoAbono = montoAbono;
		this.valorTotalDiferido = valorTotalDiferido;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.valorCuota = valorCuota;
		this.numeroCuotaPendiente = numeroCuotaPendiente;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
		this.saldoPendienteAbono = saldoPendienteAbono;
		this.valorCuotaAbono = valorCuotaAbono;
	}
	/**
	 * @return the numeroTarjetaDiferido
	 */
	public String getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}
	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	public void setNumeroTarjetaDiferido(String numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}
	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}
	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}
	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}
	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}
	/**
	 * @return the numeroBoleta
	 */
	public String getNumeroBoleta() {
		return numeroBoleta;
	}
	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	public void setNumeroBoleta(String numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}
	/**
	 * @return the numeroRecap
	 */
	public String getNumeroRecap() {
		return numeroRecap;
	}
	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	public void setNumeroRecap(String numeroRecap) {
		this.numeroRecap = numeroRecap;
	}
	/**
	 * @return the numeroVale
	 */
	public String getNumeroVale() {
		return numeroVale;
	}
	/**
	 * @param numeroVale the numeroVale to set
	 */
	public void setNumeroVale(String numeroVale) {
		this.numeroVale = numeroVale;
	}
	/**
	 * @return the fechaVale
	 */
	public String getFechaVale() {
		return fechaVale;
	}
	/**
	 * @param fechaVale the fechaVale to set
	 */
	public void setFechaVale(String fechaVale) {
		this.fechaVale = fechaVale;
	}
	/**
	 * @return the codigoAjuste
	 */
	public String getCodigoAjuste() {
		return codigoAjuste;
	}
	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	public void setCodigoAjuste(String codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}
	/**
	 * @return the montoAbono
	 */
	public String getMontoAbono() {
		return montoAbono;
	}
	/**
	 * @param montoAbono the montoAbono to set
	 */
	public void setMontoAbono(String montoAbono) {
		this.montoAbono = montoAbono;
	}
	/**
	 * @return the valorTotalDiferido
	 */
	public String getValorTotalDiferido() {
		return valorTotalDiferido;
	}
	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	public void setValorTotalDiferido(String valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}
	/**
	 * @return the saldoPendienteFecha
	 */
	public String getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}
	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	public void setSaldoPendienteFecha(String saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}
	/**
	 * @return the valorCuota
	 */
	public String getValorCuota() {
		return valorCuota;
	}
	/**
	 * @param valorCuota the valorCuota to set
	 */
	public void setValorCuota(String valorCuota) {
		this.valorCuota = valorCuota;
	}
	/**
	 * @return the numeroCuotaPendiente
	 */
	public String getNumeroCuotaPendiente() {
		return numeroCuotaPendiente;
	}
	/**
	 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
	 */
	public void setNumeroCuotaPendiente(String numeroCuotaPendiente) {
		this.numeroCuotaPendiente = numeroCuotaPendiente;
	}
	/**
	 * @return the numeroTotalCuotas
	 */
	public String getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}
	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	public void setNumeroTotalCuotas(String numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}
	/**
	 * @return the codigoMoneda
	 */
	public String getCodigoMoneda() {
		return codigoMoneda;
	}
	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	public void setCodigoMoneda(String codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}
	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}
	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}
	/**
	 * @return the codigoUnico
	 */
	public String getCodigoUnico() {
		return codigoUnico;
	}
	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	public void setCodigoUnico(String codigoUnico) {
		this.codigoUnico = codigoUnico;
	}
	/**
	 * @return the saldoPendiente
	 */
	public String getSaldoPendiente() {
		return saldoPendiente;
	}
	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	public void setSaldoPendiente(String saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}
	/**
	 * @return the saldoPendienteAbono
	 */
	public String getSaldoPendienteAbono() {
		return saldoPendienteAbono;
	}
	/**
	 * @param saldoPendienteAbono the saldoPendienteAbono to set
	 */
	public void setSaldoPendienteAbono(String saldoPendienteAbono) {
		this.saldoPendienteAbono = saldoPendienteAbono;
	}
	/**
	 * @return the valorCuotaAbono
	 */
	public String getValorCuotaAbono() {
		return valorCuotaAbono;
	}
	/**
	 * @param valorCuotaAbono the valorCuotaAbono to set
	 */
	public void setValorCuotaAbono(String valorCuotaAbono) {
		this.valorCuotaAbono = valorCuotaAbono;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/generar/model/DinBodyRequestGenerarAbono.java`

**Size**: 9,407 characters

```java
package ec.com.dinersclub.dddmodules.domain.generar.model;

import java.io.Serializable;
import java.util.List;

import ec.com.dinersclub.validador.anotacion.NotNullValidator;
import ec.com.dinersclub.validador.order.Level1;
import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyRequestGenerarAbono implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -9146190450933361095L;

	@NotNullValidator(message = "El valor del campo entidad es requerido.", code = "0002", groups = Level1.class)
	private String entidad;

	@NotNullValidator(message = "El valor del campo marca es requerido.", code = "0002", groups = Level1.class)
	private String marca;

	@NotNullValidator(message = "El valor del campo tipoTarjeta es requerido.", code = "0002", groups = Level1.class)
	private String tipoTarjeta;

	@NotNullValidator(message = "El valor del campo numeroTarjeta es requerido.", code = "0002", groups = Level1.class)
	private String numeroTarjeta;

	@NotNullValidator(message = "El valor del campo numeroIdentificacion es requerido.", code = "0002", groups = Level1.class)
	private String numeroIdentificacion;

	@NotNullValidator(message = "El valor del campo tipoIdentificacion es requerido.", code = "0002", groups = Level1.class)
	private String tipoIdentificacion;

	@NotNullValidator(message = "El valor del campo usuarioGenerico es requerido.", code = "0002", groups = Level1.class)
	private String usuarioGenerico;

	private String usuarioBiometrico;

	@NotNullValidator(message = "El valor del campo pagoBancoDiners es requerido.", code = "0002", groups = Level1.class)
	private String pagoBancoDiners;

	private String numeroCuenta;
	private String codigoConcepto;
	private String descripcionConcepto;
	private String detalleClienteFondos;

	@NotNullValidator(message = "El valor del campo pagoBancoDiners es requerido.", code = "0002", groups = Level1.class)
	private String totalAPagar;

	@NotNullValidator(message = "El valor del campo tipoCuenta es requerido.", code = "0002", groups = Level1.class)
	 private String tipoCuenta;
	 
	 @NotNullValidator(message = "El valor del campo nombreCliente es requerido.", code = "0002", groups = Level1.class)
	 private String nombreCliente;
	 
	 @NotNullValidator(message = "El valor del campo codigoBanco es requerido.", code = "0002", groups = Level1.class)
	 private String codigoBanco;
	
	// Campos_internos_para_redirecionar_t24
	private String pi;
	private String montoTotalDebitarNoti;

	private List<DiferidoAbonoGenerarRequest> listaDiferidosAbonar;

	// Constrcutor_Vacio
	public DinBodyRequestGenerarAbono() {
		super();
	}

	// Constructor_Campos
	public DinBodyRequestGenerarAbono(String entidad, String marca, String tipoTarjeta, String numeroTarjeta,
			String numeroIdentificacion, String tipoIdentificacion, String usuarioGenerico, String usuarioBiometrico,
			String pagoBancoDiners, String numeroCuenta, String codigoConcepto, String descripcionConcepto,
			String detalleClienteFondos, String totalAPagar, String tipoCuenta, String nombreCliente, String codigoBanco ,String pi, String montoTotalDebitarNoti,  List<DiferidoAbonoGenerarRequest> listaDiferidosAbonar) {
		super();
		this.entidad = entidad;
		this.marca = marca;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjeta = numeroTarjeta;
		this.numeroIdentificacion = numeroIdentificacion;
		this.tipoIdentificacion = tipoIdentificacion;
		this.usuarioGenerico = usuarioGenerico;
		this.usuarioBiometrico = usuarioBiometrico;
		this.pagoBancoDiners = pagoBancoDiners;
		this.numeroCuenta = numeroCuenta;
		this.codigoConcepto = codigoConcepto;
		this.descripcionConcepto = descripcionConcepto;
		this.detalleClienteFondos = detalleClienteFondos;
		this.totalAPagar = totalAPagar;
		this.tipoCuenta = tipoCuenta;
		this.nombreCliente = nombreCliente;
		this.codigoBanco = codigoBanco;
		this.pi = pi;
		this.montoTotalDebitarNoti = montoTotalDebitarNoti;
		this.listaDiferidosAbonar = listaDiferidosAbonar;
		
	}

	/**
	 * @return the entidad
	 */
	public String getEntidad() {
		return entidad;
	}

	/**
	 * @param entidad the entidad to set
	 */
	public void setEntidad(String entidad) {
		this.entidad = entidad;
	}

	/**
	 * @return the marca
	 */
	public String getMarca() {
		return marca;
	}

	/**
	 * @param marca the marca to set
	 */
	public void setMarca(String marca) {
		this.marca = marca;
	}

	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}

	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}

	/**
	 * @return the numeroTarjeta
	 */
	public String getNumeroTarjeta() {
		return numeroTarjeta;
	}

	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	public void setNumeroTarjeta(String numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}

	/**
	 * @return the numeroIdentificacion
	 */
	public String getNumeroIdentificacion() {
		return numeroIdentificacion;
	}

	/**
	 * @param numeroIdentificacion the numeroIdentificacion to set
	 */
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}

	/**
	 * @return the tipoIdentificacion
	 */
	public String getTipoIdentificacion() {
		return tipoIdentificacion;
	}

	/**
	 * @param tipoIdentificacion the tipoIdentificacion to set
	 */
	public void setTipoIdentificacion(String tipoIdentificacion) {
		this.tipoIdentificacion = tipoIdentificacion;
	}

	/**
	 * @return the usuarioGenerico
	 */
	public String getUsuarioGenerico() {
		return usuarioGenerico;
	}

	/**
	 * @param usuarioGenerico the usuarioGenerico to set
	 */
	public void setUsuarioGenerico(String usuarioGenerico) {
		this.usuarioGenerico = usuarioGenerico;
	}

	/**
	 * @return the usuarioBiometrico
	 */
	public String getUsuarioBiometrico() {
		return usuarioBiometrico;
	}

	/**
	 * @param usuarioBiometrico the usuarioBiometrico to set
	 */
	public void setUsuarioBiometrico(String usuarioBiometrico) {
		this.usuarioBiometrico = usuarioBiometrico;
	}

	/**
	 * @return the pagoBancoDiners
	 */
	public String getPagoBancoDiners() {
		return pagoBancoDiners;
	}

	/**
	 * @param pagoBancoDiners the pagoBancoDiners to set
	 */
	public void setPagoBancoDiners(String pagoBancoDiners) {
		this.pagoBancoDiners = pagoBancoDiners;
	}

	/**
	 * @return the numeroCuenta
	 */
	public String getNumeroCuenta() {
		return numeroCuenta;
	}

	/**
	 * @param numeroCuenta the numeroCuenta to set
	 */
	public void setNumeroCuenta(String numeroCuenta) {
		this.numeroCuenta = numeroCuenta;
	}

	/**
	 * @return the codigoConcepto
	 */
	public String getCodigoConcepto() {
		return codigoConcepto;
	}

	/**
	 * @param codigoConcepto the codigoConcepto to set
	 */
	public void setCodigoConcepto(String codigoConcepto) {
		this.codigoConcepto = codigoConcepto;
	}

	/**
	 * @return the descripcionConcepto
	 */
	public String getDescripcionConcepto() {
		return descripcionConcepto;
	}

	/**
	 * @param descripcionConcepto the descripcionConcepto to set
	 */
	public void setDescripcionConcepto(String descripcionConcepto) {
		this.descripcionConcepto = descripcionConcepto;
	}

	/**
	 * @return the detalleClienteFondos
	 */
	public String getDetalleClienteFondos() {
		return detalleClienteFondos;
	}

	/**
	 * @param detalleClienteFondos the detalleClienteFondos to set
	 */
	public void setDetalleClienteFondos(String detalleClienteFondos) {
		this.detalleClienteFondos = detalleClienteFondos;
	}

	/**
	 * @return the totalAPagar
	 */
	public String getTotalAPagar() {
		return totalAPagar;
	}

	/**
	 * @param totalAPagar the totalAPagar to set
	 */
	public void setTotalAPagar(String totalAPagar) {
		this.totalAPagar = totalAPagar;
	}
	
	/**
	 * @return the tipoCuenta
	 */
	public String getTipoCuenta() {
		return tipoCuenta;
	}

	/**
	 * @param tipoCuenta the tipoCuenta to set
	 */
	public void setTipoCuenta(String tipoCuenta) {
		this.tipoCuenta = tipoCuenta;
	}

	/**
	 * @return the nombreCliente
	 */
	public String getNombreCliente() {
		return nombreCliente;
	}

	/**
	 * @param nombreCliente the nombreCliente to set
	 */
	public void setNombreCliente(String nombreCliente) {
		this.nombreCliente = nombreCliente;
	}

	/**
	 * @return the codigoBanco
	 */
	public String getCodigoBanco() {
		return codigoBanco;
	}

	/**
	 * @param codigoBanco the codigoBanco to set
	 */
	public void setCodigoBanco(String codigoBanco) {
		this.codigoBanco = codigoBanco;
	}

	/**
	 * @return the pi
	 */
	public String getPi() {
		return pi;
	}

	/**
	 * @param pi the pi to set
	 */
	public void setPi(String pi) {
		this.pi = pi;
	}

	/**
	 * @return the montoTotalDebitarNoti
	 */
	public String getMontoTotalDebitarNoti() {
		return montoTotalDebitarNoti;
	}

	/**
	 * @param montoTotalDebitarNoti the montoTotalDebitarNoti to set
	 */
	public void setMontoTotalDebitarNoti(String montoTotalDebitarNoti) {
		this.montoTotalDebitarNoti = montoTotalDebitarNoti;
	}

	/**
	 * @return the listaDiferidosAbonar
	 */
	public List<DiferidoAbonoGenerarRequest> getListaDiferidosAbonar() {
		return listaDiferidosAbonar;
	}

	/**
	 * @param listaDiferidosAbonar the listaDiferidosAbonar to set
	 */
	public void setListaDiferidosAbonar(List<DiferidoAbonoGenerarRequest> listaDiferidosAbonar) {
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/generar/model/DinBodyResponseGenerarAbono.java`

**Size**: 2,348 characters

```java
package ec.com.dinersclub.dddmodules.domain.generar.model;

import java.io.Serializable;
import java.util.List;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseGenerarAbono implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -2244868392231164843L;
	
	 private String codigoTransaccion;
	 private String descripcionEstado;
	 private String fecha;
	 private String hora;
	 private List<DiferidoAbonoGenerarResponse> listaDiferidosAbonar;
	 
	//Constrcutor_Vacio 
	public DinBodyResponseGenerarAbono() {
		super();
	}
	
	//Constrcutor_Campos
	public DinBodyResponseGenerarAbono(String codigoTransaccion, String descripcionEstado, String fecha, String hora,
			List<DiferidoAbonoGenerarResponse> listaDiferidosAbonar) {
		super();
		this.codigoTransaccion = codigoTransaccion;
		this.descripcionEstado = descripcionEstado;
		this.fecha = fecha;
		this.hora = hora;
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}
	/**
	 * @return the codigoTransaccion
	 */
	public String getCodigoTransaccion() {
		return codigoTransaccion;
	}
	/**
	 * @param codigoTransaccion the codigoTransaccion to set
	 */
	public void setCodigoTransaccion(String codigoTransaccion) {
		this.codigoTransaccion = codigoTransaccion;
	}
	/**
	 * @return the descripcionEstado
	 */
	public String getDescripcionEstado() {
		return descripcionEstado;
	}
	/**
	 * @param descripcionEstado the descripcionEstado to set
	 */
	public void setDescripcionEstado(String descripcionEstado) {
		this.descripcionEstado = descripcionEstado;
	}
	/**
	 * @return the fecha
	 */
	public String getFecha() {
		return fecha;
	}
	/**
	 * @param fecha the fecha to set
	 */
	public void setFecha(String fecha) {
		this.fecha = fecha;
	}
	/**
	 * @return the hora
	 */
	public String getHora() {
		return hora;
	}
	/**
	 * @param hora the hora to set
	 */
	public void setHora(String hora) {
		this.hora = hora;
	}
	/**
	 * @return the listaDiferidosAbonar
	 */
	public List<DiferidoAbonoGenerarResponse> getListaDiferidosAbonar() {
		return listaDiferidosAbonar;
	}
	/**
	 * @param listaDiferidosAbonar the listaDiferidosAbonar to set
	 */
	public void setListaDiferidosAbonar(List<DiferidoAbonoGenerarResponse> listaDiferidosAbonar) {
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/repository/ICalcularAbonoRepository.java`

**Size**: 592 characters

```java
package ec.com.dinersclub.dddmodules.domain.repository;

import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyRequestCalcularAbono;
import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyResponseCalcularAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface ICalcularAbonoRepository {
	
	ResponseMs<DinBodyResponseCalcularAbono> calcularAbono(
			RequestMs<DinBodyRequestCalcularAbono> command) throws AbstractMsExcepcion, IllegalAccessException;

}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/repository/IConsultarAbonoRepository.java`

**Size**: 600 characters

```java
package ec.com.dinersclub.dddmodules.domain.repository;

import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyRequestConsultarAbono;
import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyResponseConsultarAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface IConsultarAbonoRepository {
	
	ResponseMs<DinBodyResponseConsultarAbono> consultarAbono(
			RequestMs<DinBodyRequestConsultarAbono> command) throws AbstractMsExcepcion, IllegalAccessException;

}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/repository/IGenerarAbonoRepository.java`

**Size**: 584 characters

```java
package ec.com.dinersclub.dddmodules.domain.repository;

import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyResponseGenerarAbono;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface IGenerarAbonoRepository {

	ResponseMs<DinBodyResponseGenerarAbono> generarAbono(
			RequestMs<DinBodyRequestGenerarAbono> command) throws AbstractMsExcepcion, IllegalAccessException;
	
}

```

---

File ends here
File starts here
### 📝 `infrastructure/pom.xml`

**Size**: 798 characters

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0"
	xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
	xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
	<modelVersion>4.0.0</modelVersion>
	<groupId>ec.com.dinersclub.dddmodules.infrastructure</groupId>
	<artifactId>infrastructure</artifactId>

	<packaging>jar</packaging>

	<parent>
		<groupId>ec.com.dinersclub.dddmodules</groupId>
		<artifactId>msd-pro-tar-dc-abonos-diferidos</artifactId>
		<version>0.0.0</version>
		<relativePath>../pom.xml</relativePath>
	</parent>

	<dependencies>
		<dependency>
			<groupId>ec.com.dinersclub.dddmodules.domain</groupId>
			<artifactId>domain</artifactId>
			<version>${project.parent.version}</version>
		</dependency>		
	</dependencies>
	
</project>
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/calcular/model/Bcnams062CalcularEntrada.java`

**Size**: 3,892 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.calcular.model;

import java.io.Serializable;
import java.math.BigDecimal;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Bcnams062CalcularEntrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -7856348060039766293L;
	
	 private String entidad;
	 private String marca;
	 private String tipoTarjeta;
	 private BigDecimal numeroTarjeta;
	 private String numeroIdentificacion;
	 private String usuarioGenerico;
	 private String usuarioBiometrico;
	 private List<DiferidosAbonoCalcularEntrada> listaDiferidosCalcularAbonos;

	//Constructor_Vacio
	public Bcnams062CalcularEntrada() {
		super();
	}

	//Constructor_Campos
	public Bcnams062CalcularEntrada(String entidad, String marca, String tipoTarjeta, BigDecimal numeroTarjeta,
			String numeroIdentificacion, String usuarioGenerico, String usuarioBiometrico,
			List<DiferidosAbonoCalcularEntrada> listaDiferidosCalcularAbonos) {
		super();
		this.entidad = entidad;
		this.marca = marca;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjeta = numeroTarjeta;
		this.numeroIdentificacion = numeroIdentificacion;
		this.usuarioGenerico = usuarioGenerico;
		this.usuarioBiometrico = usuarioBiometrico;
		this.listaDiferidosCalcularAbonos = listaDiferidosCalcularAbonos;
	}

	/**
	 * @return the entidad
	 */
	public String getEntidad() {
		return entidad;
	}

	/**
	 * @param entidad the entidad to set
	 */
	@JsonSetter("PENTIDAD")
	public void setEntidad(String entidad) {
		this.entidad = entidad;
	}

	/**
	 * @return the marca
	 */
	public String getMarca() {
		return marca;
	}

	/**
	 * @param marca the marca to set
	 */
	@JsonSetter("PMARCA")
	public void setMarca(String marca) {
		this.marca = marca;
	}

	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}

	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	@JsonSetter("PTIPTAR")
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}

	/**
	 * @return the numeroTarjeta
	 */
	public BigDecimal getNumeroTarjeta() {
		return numeroTarjeta;
	}

	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	@JsonSetter("PNUMTARJ")
	public void setNumeroTarjeta(BigDecimal numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}

	/**
	 * @return the numeroIdentificacion
	 */
	public String getNumeroIdentificacion() {
		return numeroIdentificacion;
	}

	/**
	 * @param numeroIdentificacion the numeroIdentificacion to set
	 */
	@JsonSetter("PIDENTI")
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}

	/**
	 * @return the usuarioGenerico
	 */
	public String getUsuarioGenerico() {
		return usuarioGenerico;
	}

	/**
	 * @param usuarioGenerico the usuarioGenerico to set
	 */
	@JsonSetter("PUSUEJE")
	public void setUsuarioGenerico(String usuarioGenerico) {
		this.usuarioGenerico = usuarioGenerico;
	}

	/**
	 * @return the usuarioBiometrico
	 */
	public String getUsuarioBiometrico() {
		return usuarioBiometrico;
	}

	/**
	 * @param usuarioBiometrico the usuarioBiometrico to set
	 */
	@JsonSetter("PUSUBIO")
	public void setUsuarioBiometrico(String usuarioBiometrico) {
		this.usuarioBiometrico = usuarioBiometrico;
	}

	/**
	 * @return the listaDiferidosCalcularAbonos
	 */
	public List<DiferidosAbonoCalcularEntrada> getListaDiferidosCalcularAbonos() {
		return listaDiferidosCalcularAbonos;
	}

	/**
	 * @param listaDiferidosCalcularAbonos the listaDiferidosCalcularAbonos to set
	 */
	@JsonSetter("PLISTADIF")
	public void setListaDiferidosCalcularAbonos(List<DiferidosAbonoCalcularEntrada> listaDiferidosCalcularAbonos) {
		this.listaDiferidosCalcularAbonos = listaDiferidosCalcularAbonos;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/calcular/model/Bcnams062CalcularSalida.java`

**Size**: 2,619 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.calcular.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Bcnams062CalcularSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 1106193279281943945L;
	
	 private List<CalcularBcnams062Salida> listaDiferidosCalcularAbonos;
	 private String codigoTransaccion;
	 private String descripcionEstado;
	 private String fecha;
	 private String hora;

	//Constructor_Vacio
	public Bcnams062CalcularSalida() {
		super();
	}

	//Constructor_Campos
	public Bcnams062CalcularSalida(List<CalcularBcnams062Salida> listaDiferidosCalcularAbonos, String codigoTransaccion,
			String descripcionEstado, String fecha, String hora) {
		super();
		this.listaDiferidosCalcularAbonos = listaDiferidosCalcularAbonos;
		this.codigoTransaccion = codigoTransaccion;
		this.descripcionEstado = descripcionEstado;
		this.fecha = fecha;
		this.hora = hora;
	}

	/**
	 * @return the listaDiferidosCalcularAbonos
	 */
	public List<CalcularBcnams062Salida> getListaDiferidosCalcularAbonos() {
		return listaDiferidosCalcularAbonos;
	}

	/**
	 * @param listaDiferidosCalcularAbonos the listaDiferidosCalcularAbonos to set
	 */
	@JsonSetter("OUTLISTADIF")
	public void setListaDiferidosCalcularAbonos(List<CalcularBcnams062Salida> listaDiferidosCalcularAbonos) {
		this.listaDiferidosCalcularAbonos = listaDiferidosCalcularAbonos;
	}

	/**
	 * @return the codigoTransaccion
	 */
	public String getCodigoTransaccion() {
		return codigoTransaccion;
	}

	/**
	 * @param codigoTransaccion the codigoTransaccion to set
	 */
	@JsonSetter("PCODERROR")
	public void setCodigoTransaccion(String codigoTransaccion) {
		this.codigoTransaccion = codigoTransaccion;
	}

	/**
	 * @return the descripcionEstado
	 */
	public String getDescripcionEstado() {
		return descripcionEstado;
	}

	/**
	 * @param descripcionEstado the descripcionEstado to set
	 */
	@JsonSetter("PDESERROR")
	public void setDescripcionEstado(String descripcionEstado) {
		this.descripcionEstado = descripcionEstado;
	}

	/**
	 * @return the fecha
	 */
	public String getFecha() {
		return fecha;
	}

	/**
	 * @param fecha the fecha to set
	 */
	@JsonSetter("PFECERROR")
	public void setFecha(String fecha) {
		this.fecha = fecha;
	}

	/**
	 * @return the hora
	 */
	public String getHora() {
		return hora;
	}

	/**
	 * @param hora the hora to set
	 */
	@JsonSetter("PHORERROR")
	public void setHora(String hora) {
		this.hora = hora;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/calcular/model/CalcularBcnams062.java`

**Size**: 9,113 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.calcular.model;

import java.io.Serializable;
import java.math.BigDecimal;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class CalcularBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1848362062305479057L;
	
	  private BigDecimal numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private String nombreEstablecimiento;
	  private BigDecimal numeroBoleta;
	  private BigDecimal numeroRecap;
	  private BigDecimal numeroVale;
	  private BigDecimal fechaVale;
	  private BigDecimal codigoAjuste;
	  private BigDecimal montoAbono;
	  private BigDecimal valorTotalDiferido;
	  private BigDecimal saldoPendienteFecha;
	  private BigDecimal valorCuota;
	  private BigDecimal numeroCuotaPendiente;
	  private BigDecimal numeroTotalCuotas;
	  private BigDecimal codigoMoneda;
	  private String tipoDiferido;
	  private BigDecimal codigoUnico;
	  private BigDecimal saldoPendiente;
	  private BigDecimal saldoPendienteAbono;
	  private BigDecimal valorCuotaAbono;
	  
	//Constrcutor_Vacio
		public CalcularBcnams062() {
			super();
		}
		
		//Constructor_Campos
		public CalcularBcnams062(BigDecimal numeroTarjetaDiferido, String codigoEstablecimiento,
				String nombreEstablecimiento, BigDecimal numeroBoleta, BigDecimal numeroRecap, BigDecimal numeroVale,
				BigDecimal fechaVale, BigDecimal codigoAjuste, BigDecimal montoAbono, BigDecimal valorTotalDiferido,
				BigDecimal saldoPendienteFecha, BigDecimal valorCuota, BigDecimal numeroCuotaPendiente,
				BigDecimal numeroTotalCuotas, BigDecimal codigoMoneda, String tipoDiferido, BigDecimal codigoUnico,
				BigDecimal saldoPendiente, BigDecimal saldoPendienteAbono, BigDecimal valorCuotaAbono) {
			super();
			this.numeroTarjetaDiferido = numeroTarjetaDiferido;
			this.codigoEstablecimiento = codigoEstablecimiento;
			this.nombreEstablecimiento = nombreEstablecimiento;
			this.numeroBoleta = numeroBoleta;
			this.numeroRecap = numeroRecap;
			this.numeroVale = numeroVale;
			this.fechaVale = fechaVale;
			this.codigoAjuste = codigoAjuste;
			this.montoAbono = montoAbono;
			this.valorTotalDiferido = valorTotalDiferido;
			this.saldoPendienteFecha = saldoPendienteFecha;
			this.valorCuota = valorCuota;
			this.numeroCuotaPendiente = numeroCuotaPendiente;
			this.numeroTotalCuotas = numeroTotalCuotas;
			this.codigoMoneda = codigoMoneda;
			this.tipoDiferido = tipoDiferido;
			this.codigoUnico = codigoUnico;
			this.saldoPendiente = saldoPendiente;
			this.saldoPendienteAbono = saldoPendienteAbono;
			this.valorCuotaAbono = valorCuotaAbono;
		}



		/**
		 * @return the numeroTarjetaDiferido
		 */
		public BigDecimal getNumeroTarjetaDiferido() {
			return numeroTarjetaDiferido;
		}

		/**
		 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
		 */
		@JsonSetter("PTARJDIF")
		public void setNumeroTarjetaDiferido(BigDecimal numeroTarjetaDiferido) {
			this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		}

		/**
		 * @return the codigoEstablecimiento
		 */
		public String getCodigoEstablecimiento() {
			return codigoEstablecimiento;
		}

		/**
		 * @param codigoEstablecimiento the codigoEstablecimiento to set
		 */
		@JsonSetter("PCODEST")
		public void setCodigoEstablecimiento(String codigoEstablecimiento) {
			this.codigoEstablecimiento = codigoEstablecimiento;
		}

		/**
		 * @return the nombreEstablecimiento
		 */
		public String getNombreEstablecimiento() {
			return nombreEstablecimiento;
		}

		/**
		 * @param nombreEstablecimiento the nombreEstablecimiento to set
		 */
		@JsonSetter("PNOMEST")
		public void setNombreEstablecimiento(String nombreEstablecimiento) {
			this.nombreEstablecimiento = nombreEstablecimiento;
		}

		/**
		 * @return the numeroBoleta
		 */
		public BigDecimal getNumeroBoleta() {
			return numeroBoleta;
		}

		/**
		 * @param numeroBoleta the numeroBoleta to set
		 */
		@JsonSetter("PNUMBOL")
		public void setNumeroBoleta(BigDecimal numeroBoleta) {
			this.numeroBoleta = numeroBoleta;
		}

		/**
		 * @return the numeroRecap
		 */
		public BigDecimal getNumeroRecap() {
			return numeroRecap;
		}

		/**
		 * @param numeroRecap the numeroRecap to set
		 */
		@JsonSetter("PNUMREC")
		public void setNumeroRecap(BigDecimal numeroRecap) {
			this.numeroRecap = numeroRecap;
		}

		/**
		 * @return the numeroVale
		 */
		public BigDecimal getNumeroVale() {
			return numeroVale;
		}

		/**
		 * @param numeroVale the numeroVale to set
		 */
		@JsonSetter("PNUMVAL")
		public void setNumeroVale(BigDecimal numeroVale) {
			this.numeroVale = numeroVale;
		}

		/**
		 * @return the fechaVale
		 */
		public BigDecimal getFechaVale() {
			return fechaVale;
		}

		/**
		 * @param fechaVale the fechaVale to set
		 */
		@JsonSetter("PFECVAL")
		public void setFechaVale(BigDecimal fechaVale) {
			this.fechaVale = fechaVale;
		}

		/**
		 * @return the codigoAjuste
		 */
		public BigDecimal getCodigoAjuste() {
			return codigoAjuste;
		}

		/**
		 * @param codigoAjuste the codigoAjuste to set
		 */
		@JsonSetter("PCODAJU")
		public void setCodigoAjuste(BigDecimal codigoAjuste) {
			this.codigoAjuste = codigoAjuste;
		}

		/**
		 * @return the montoAbono
		 */
		public BigDecimal getMontoAbono() {
			return montoAbono;
		}

		/**
		 * @param montoAbono the montoAbono to set
		 */
		@JsonSetter("PMONABO")
		public void setMontoAbono(BigDecimal montoAbono) {
			this.montoAbono = montoAbono;
		}

		/**
		 * @return the valorTotalDiferido
		 */
		public BigDecimal getValorTotalDiferido() {
			return valorTotalDiferido;
		}

		/**
		 * @param valorTotalDiferido the valorTotalDiferido to set
		 */
		@JsonSetter("PVALDIF")
		public void setValorTotalDiferido(BigDecimal valorTotalDiferido) {
			this.valorTotalDiferido = valorTotalDiferido;
		}

		/**
		 * @return the saldoPendienteFecha
		 */
		public BigDecimal getSaldoPendienteFecha() {
			return saldoPendienteFecha;
		}

		/**
		 * @param saldoPendienteFecha the saldoPendienteFecha to set
		 */
		@JsonSetter("PSALDOP")
		public void setSaldoPendienteFecha(BigDecimal saldoPendienteFecha) {
			this.saldoPendienteFecha = saldoPendienteFecha;
		}

		/**
		 * @return the valorCuota
		 */
		public BigDecimal getValorCuota() {
			return valorCuota;
		}

		/**
		 * @param valorCuota the valorCuota to set
		 */
		@JsonSetter("PVALCUO")
		public void setValorCuota(BigDecimal valorCuota) {
			this.valorCuota = valorCuota;
		}

		/**
		 * @return the numeroCuotaPendiente
		 */
		public BigDecimal getNumeroCuotaPendiente() {
			return numeroCuotaPendiente;
		}

		/**
		 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
		 */
		@JsonSetter("PCUOPEN")
		public void setNumeroCuotaPendiente(BigDecimal numeroCuotaPendiente) {
			this.numeroCuotaPendiente = numeroCuotaPendiente;
		}

		/**
		 * @return the numeroTotalCuotas
		 */
		public BigDecimal getNumeroTotalCuotas() {
			return numeroTotalCuotas;
		}

		/**
		 * @param numeroTotalCuotas the numeroTotalCuotas to set
		 */
		@JsonSetter("PCUOTOT")
		public void setNumeroTotalCuotas(BigDecimal numeroTotalCuotas) {
			this.numeroTotalCuotas = numeroTotalCuotas;
		}

		/**
		 * @return the codigoMoneda
		 */
		public BigDecimal getCodigoMoneda() {
			return codigoMoneda;
		}

		/**
		 * @param codigoMoneda the codigoMoneda to set
		 */
		@JsonSetter("PMONEDA")
		public void setCodigoMoneda(BigDecimal codigoMoneda) {
			this.codigoMoneda = codigoMoneda;
		}

		/**
		 * @return the tipoDiferido
		 */
		public String getTipoDiferido() {
			return tipoDiferido;
		}

		/**
		 * @param tipoDiferido the tipoDiferido to set
		 */
		@JsonSetter("PTIPDIF")
		public void setTipoDiferido(String tipoDiferido) {
			this.tipoDiferido = tipoDiferido;
		}

		/**
		 * @return the codigoUnico
		 */
		public BigDecimal getCodigoUnico() {
			return codigoUnico;
		}

		/**
		 * @param codigoUnico the codigoUnico to set
		 */
		@JsonSetter("PCODUNI")
		public void setCodigoUnico(BigDecimal codigoUnico) {
			this.codigoUnico = codigoUnico;
		}

		/**
		 * @return the saldoPendiente
		 */
		public BigDecimal getSaldoPendiente() {
			return saldoPendiente;
		}

		/**
		 * @param saldoPendiente the saldoPendiente to set
		 */
		@JsonSetter("PSALPEN")
		public void setSaldoPendiente(BigDecimal saldoPendiente) {
			this.saldoPendiente = saldoPendiente;
		}

		/**
		 * @return the saldoPendienteAbono
		 */
		public BigDecimal getSaldoPendienteAbono() {
			return saldoPendienteAbono;
		}

		/**
		 * @param saldoPendienteAbono the saldoPendienteAbono to set
		 */
		@JsonSetter("PNSALDO")
		public void setSaldoPendienteAbono(BigDecimal saldoPendienteAbono) {
			this.saldoPendienteAbono = saldoPendienteAbono;
		}

		/**
		 * @return the valorCuotaAbono
		 */
		public BigDecimal getValorCuotaAbono() {
			return valorCuotaAbono;
		}

		/**
		 * @param valorCuotaAbono the valorCuotaAbono to set
		 */
		@JsonSetter("PNCUOTA")
		public void setValorCuotaAbono(BigDecimal valorCuotaAbono) {
			this.valorCuotaAbono = valorCuotaAbono;
		}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/calcular/model/CalcularBcnams062Salida.java`

**Size**: 1,007 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.calcular.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class CalcularBcnams062Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 8664878387146755982L;
	
	private CalcularBcnams062 calcularBcnams062;

	//Constrcutor_Vacio
	public CalcularBcnams062Salida() {
		super();
	}

	//Constrcutor_Campos
	public CalcularBcnams062Salida(CalcularBcnams062 calcularBcnams062) {
		super();
		this.calcularBcnams062 = calcularBcnams062;
	}

	/**
	 * @return the calcularBcnams062
	 */
	public CalcularBcnams062 getCalcularBcnams062() {
		return calcularBcnams062;
	}

	/**
	 * @param calcularBcnams062 the calcularBcnams062 to set
	 */
	@JsonSetter("OUTLISTADIF")
	public void setCalcularBcnams062(CalcularBcnams062 calcularBcnams062) {
		this.calcularBcnams062 = calcularBcnams062;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/calcular/model/DiferidosAbonoCalcularEntrada.java`

**Size**: 8,815 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.calcular.model;

import java.io.Serializable;
import java.math.BigDecimal;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DiferidosAbonoCalcularEntrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -8178162312893419992L;
	
	private BigDecimal numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private String nombreEstablecimiento;
	  private BigDecimal numeroBoleta;
	  private BigDecimal numeroRecap;
	  private BigDecimal numeroVale;
	  private BigDecimal fechaVale;
	  private BigDecimal codigoAjuste;
	  private BigDecimal montoAbono;
	  private BigDecimal valorTotalDiferido;
	  private BigDecimal saldoPendienteFecha;
	  private BigDecimal valorCuota;
	  private BigDecimal numeroCuotaPendiente;
	  private BigDecimal numeroTotalCuotas;
	  private BigDecimal codigoMoneda;
	  private String tipoDiferido;
	  private BigDecimal codigoUnico;
	  private BigDecimal saldoPendiente;
	  private BigDecimal saldoPendienteAbono;
	  private BigDecimal valorCuotaAbono;
	  
	//Constructor_Vacio
	public DiferidosAbonoCalcularEntrada() {
		super();
	}
	
	//Constructor_Campos
	public DiferidosAbonoCalcularEntrada(BigDecimal numeroTarjetaDiferido, String codigoEstablecimiento,
			String nombreEstablecimiento, BigDecimal numeroBoleta, BigDecimal numeroRecap, BigDecimal numeroVale,
			BigDecimal fechaVale, BigDecimal codigoAjuste, BigDecimal montoAbono, BigDecimal valorTotalDiferido,
			BigDecimal saldoPendienteFecha, BigDecimal valorCuota, BigDecimal numeroCuotaPendiente,
			BigDecimal numeroTotalCuotas, BigDecimal codigoMoneda, String tipoDiferido, BigDecimal codigoUnico,
			BigDecimal saldoPendiente, BigDecimal saldoPendienteAbono, BigDecimal valorCuotaAbono) {
		super();
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.montoAbono = montoAbono;
		this.valorTotalDiferido = valorTotalDiferido;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.valorCuota = valorCuota;
		this.numeroCuotaPendiente = numeroCuotaPendiente;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
		this.saldoPendienteAbono = saldoPendienteAbono;
		this.valorCuotaAbono = valorCuotaAbono;
	}
	/**
	 * @return the numeroTarjetaDiferido
	 */
	public BigDecimal getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}
	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	@JsonSetter("PTARJDIF")
	public void setNumeroTarjetaDiferido(BigDecimal numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}
	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}
	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	@JsonSetter("PCODEST")
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}
	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}
	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	@JsonSetter("PNOMEST")
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}
	/**
	 * @return the numeroBoleta
	 */
	public BigDecimal getNumeroBoleta() {
		return numeroBoleta;
	}
	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	@JsonSetter("PNUMBOL")
	public void setNumeroBoleta(BigDecimal numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}
	/**
	 * @return the numeroRecap
	 */
	public BigDecimal getNumeroRecap() {
		return numeroRecap;
	}
	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	@JsonSetter("PNUMREC")
	public void setNumeroRecap(BigDecimal numeroRecap) {
		this.numeroRecap = numeroRecap;
	}
	/**
	 * @return the numeroVale
	 */
	public BigDecimal getNumeroVale() {
		return numeroVale;
	}
	/**
	 * @param numeroVale the numeroVale to set
	 */
	@JsonSetter("PNUMVAL")
	public void setNumeroVale(BigDecimal numeroVale) {
		this.numeroVale = numeroVale;
	}
	/**
	 * @return the fechaVale
	 */
	public BigDecimal getFechaVale() {
		return fechaVale;
	}
	/**
	 * @param fechaVale the fechaVale to set
	 */
	@JsonSetter("PFECVAL")
	public void setFechaVale(BigDecimal fechaVale) {
		this.fechaVale = fechaVale;
	}
	/**
	 * @return the codigoAjuste
	 */
	public BigDecimal getCodigoAjuste() {
		return codigoAjuste;
	}
	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	@JsonSetter("PCODAJU")
	public void setCodigoAjuste(BigDecimal codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}
	/**
	 * @return the montoAbono
	 */
	public BigDecimal getMontoAbono() {
		return montoAbono;
	}
	/**
	 * @param montoAbono the montoAbono to set
	 */
	@JsonSetter("PMONABO")
	public void setMontoAbono(BigDecimal montoAbono) {
		this.montoAbono = montoAbono;
	}
	/**
	 * @return the valorTotalDiferido
	 */
	public BigDecimal getValorTotalDiferido() {
		return valorTotalDiferido;
	}
	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	@JsonSetter("PVALDIF")
	public void setValorTotalDiferido(BigDecimal valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}
	/**
	 * @return the saldoPendienteFecha
	 */
	public BigDecimal getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}
	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	@JsonSetter("PSALDOP")
	public void setSaldoPendienteFecha(BigDecimal saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}
	/**
	 * @return the valorCuota
	 */
	public BigDecimal getValorCuota() {
		return valorCuota;
	}
	/**
	 * @param valorCuota the valorCuota to set
	 */
	@JsonSetter("PVALCUO")
	public void setValorCuota(BigDecimal valorCuota) {
		this.valorCuota = valorCuota;
	}
	/**
	 * @return the numeroCuotaPendiente
	 */
	public BigDecimal getNumeroCuotaPendiente() {
		return numeroCuotaPendiente;
	}
	/**
	 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
	 */
	@JsonSetter("PCUOPEN")
	public void setNumeroCuotaPendiente(BigDecimal numeroCuotaPendiente) {
		this.numeroCuotaPendiente = numeroCuotaPendiente;
	}
	/**
	 * @return the numeroTotalCuotas
	 */
	public BigDecimal getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}
	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	@JsonSetter("PCUOTOT")
	public void setNumeroTotalCuotas(BigDecimal numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}
	/**
	 * @return the codigoMoneda
	 */
	public BigDecimal getCodigoMoneda() {
		return codigoMoneda;
	}
	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	@JsonSetter("PMONEDA")
	public void setCodigoMoneda(BigDecimal codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}
	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}
	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	@JsonSetter("PTIPDIF")
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}
	/**
	 * @return the codigoUnico
	 */
	public BigDecimal getCodigoUnico() {
		return codigoUnico;
	}
	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	@JsonSetter("PCODUNI")
	public void setCodigoUnico(BigDecimal codigoUnico) {
		this.codigoUnico = codigoUnico;
	}
	/**
	 * @return the saldoPendiente
	 */
	public BigDecimal getSaldoPendiente() {
		return saldoPendiente;
	}
	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	@JsonSetter("PSALPEN")
	public void setSaldoPendiente(BigDecimal saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}

	/**
	 * @return the saldoPendienteAbono
	 */
	public BigDecimal getSaldoPendienteAbono() {
		return saldoPendienteAbono;
	}

	/**
	 * @param saldoPendienteAbono the saldoPendienteAbono to set
	 */
	@JsonSetter("PNSALDO")
	public void setSaldoPendienteAbono(BigDecimal saldoPendienteAbono) {
		this.saldoPendienteAbono = saldoPendienteAbono;
	}

	/**
	 * @return the valorCuotaAbono
	 */
	public BigDecimal getValorCuotaAbono() {
		return valorCuotaAbono;
	}

	/**
	 * @param valorCuotaAbono the valorCuotaAbono to set
	 */
	@JsonSetter("PNCUOTA")
	public void setValorCuotaAbono(BigDecimal valorCuotaAbono) {
		this.valorCuotaAbono = valorCuotaAbono;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/calcular/model/DinBodyRequestCalcularBcnams062.java`

**Size**: 1,145 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.calcular.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyRequestCalcularBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 2444809300225892548L;
	
	private Bcnams062CalcularEntrada bcnams062CalcularEntrada;

	//Constructor_Vacio
	public DinBodyRequestCalcularBcnams062() {
		super();
	}

	//Constructor_Campos
	public DinBodyRequestCalcularBcnams062(Bcnams062CalcularEntrada bcnams062CalcularEntrada) {
		super();
		this.bcnams062CalcularEntrada = bcnams062CalcularEntrada;
	}

	/**
	 * @return the bcnams062CalcularEntrada
	 */
	public Bcnams062CalcularEntrada getBcnams062CalcularEntrada() {
		return bcnams062CalcularEntrada;
	}

	/**
	 * @param bcnams062CalcularEntrada the bcnams062CalcularEntrada to set
	 */
	@JsonSetter("INPUTDS")
	public void setBcnams062CalcularEntrada(Bcnams062CalcularEntrada bcnams062CalcularEntrada) {
		this.bcnams062CalcularEntrada = bcnams062CalcularEntrada;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/calcular/model/DinBodyResponseCalcularBcnams062.java`

**Size**: 1,133 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.calcular.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseCalcularBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -4428532509375771777L;
	
	private Bcnams062CalcularSalida bcnams062CalcularSalida;

	//Constructor_Vacio
	public DinBodyResponseCalcularBcnams062() {
		super();
	}

	//Constructor_Campos
	public DinBodyResponseCalcularBcnams062(Bcnams062CalcularSalida bcnams062CalcularSalida) {
		super();
		this.bcnams062CalcularSalida = bcnams062CalcularSalida;
	}

	/**
	 * @return the bcnams062CalcularSalida
	 */
	public Bcnams062CalcularSalida getBcnams062CalcularSalida() {
		return bcnams062CalcularSalida;
	}

	/**
	 * @param bcnams062CalcularSalida the bcnams062CalcularSalida to set
	 */
	@JsonSetter("OUTPUTDS")
	public void setBcnams062CalcularSalida(Bcnams062CalcularSalida bcnams062CalcularSalida) {
		this.bcnams062CalcularSalida = bcnams062CalcularSalida;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultar/model/Bcnams062ConsultarEntrada.java`

**Size**: 3,624 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultar.model;

import java.io.Serializable;
import java.math.BigDecimal;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Bcnams062ConsultarEntrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -7779421538231979350L;
	
	private String entidad;
	private String marca;
	private String tipoTarjeta;
	private BigDecimal numeroTarjeta;
	private String numeroIdentificacion;
	private String filtroBusqueda;
	private BigDecimal cantidadRegistros;
	private BigDecimal numeroPaginaActual;
	
	//Constructor_Vacio
	public Bcnams062ConsultarEntrada() {
		super();
	}
	
	//Constructor_Campos
	public Bcnams062ConsultarEntrada(String entidad, String marca, String tipoTarjeta, BigDecimal numeroTarjeta,
			String numeroIdentificacion, BigDecimal cantidadRegistros, BigDecimal numeroPaginaActual, String filtroBusqueda) {
		super();
		this.entidad = entidad;
		this.marca = marca;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjeta = numeroTarjeta;
		this.numeroIdentificacion = numeroIdentificacion;
		this.cantidadRegistros = cantidadRegistros;
		this.numeroPaginaActual = numeroPaginaActual;
		this.filtroBusqueda = filtroBusqueda;
	}
	/**
	 * @return the entidad
	 */
	public String getEntidad() {
		return entidad;
	}
	/**
	 * @param entidad the entidad to set
	 */
	@JsonSetter("PENTIDAD")
	public void setEntidad(String entidad) {
		this.entidad = entidad;
	}
	/**
	 * @return the marca
	 */
	public String getMarca() {
		return marca;
	}
	/**
	 * @param marca the marca to set
	 */
	@JsonSetter("PMARCA")
	public void setMarca(String marca) {
		this.marca = marca;
	}
	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}
	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	@JsonSetter("PTIPTAR")
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}
	/**
	 * @return the numeroTarjeta
	 */
	public BigDecimal getNumeroTarjeta() {
		return numeroTarjeta;
	}
	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	@JsonSetter("PNUMTARJ")
	public void setNumeroTarjeta(BigDecimal numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}
	/**
	 * @return the numeroIdentificacion
	 */
	public String getNumeroIdentificacion() {
		return numeroIdentificacion;
	}
	/**
	 * @param numeroIdentificacion the numeroIdentificacion to set
	 */
	@JsonSetter("PIDENTI")
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}
	
	/**
	 * @return the filtroBusqueda
	 */
	public String getFiltroBusqueda() {
		return filtroBusqueda;
	}

	/**
	 * @param filtroBusqueda the filtroBusqueda to set
	 */
	@JsonSetter("PFILTRO")
	public void setFiltroBusqueda(String filtroBusqueda) {
		this.filtroBusqueda = filtroBusqueda;
	}

	/**
	 * @return the cantidadRegistros
	 */
	public BigDecimal getCantidadRegistros() {
		return cantidadRegistros;
	}
	/**
	 * @param cantidadRegistros the cantidadRegistros to set
	 */
	@JsonSetter("PREGPAG")
	public void setCantidadRegistros(BigDecimal cantidadRegistros) {
		this.cantidadRegistros = cantidadRegistros;
	}
	/**
	 * @return the numeroPaginaActual
	 */
	public BigDecimal getNumeroPaginaActual() {
		return numeroPaginaActual;
	}
	/**
	 * @param numeroPaginaActual the numeroPaginaActual to set
	 */
	@JsonSetter("PPAGACT")
	public void setNumeroPaginaActual(BigDecimal numeroPaginaActual) {
		this.numeroPaginaActual = numeroPaginaActual;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultar/model/Bcnams062ConsultarSalida.java`

**Size**: 3,729 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultar.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Bcnams062ConsultarSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -7384072821897394358L;
	
	private String numeroTotalPaginas; 
	private String usuarioGenerico;
	private String codigoError;
	private String descripcionError;
	private String fechaError;
	private String horaError;
	private String urlImagen;
	private List<ConsultarBcnams062Salida> listaDiferidosAbonar;
	
	//Constructor_Vacio
	public Bcnams062ConsultarSalida() {
		super();
	}
	
	//Constructor_Campos
	public Bcnams062ConsultarSalida(String numeroTotalPaginas, String usuarioGenerico, String codigoError,
			String descripcionError, String fechaError, String horaError, String urlImagen,
			List<ConsultarBcnams062Salida> listaDiferidosAbonar) {
		super();
		this.numeroTotalPaginas = numeroTotalPaginas;
		this.usuarioGenerico = usuarioGenerico;
		this.codigoError = codigoError;
		this.descripcionError = descripcionError;
		this.fechaError = fechaError;
		this.horaError = horaError;
		this.urlImagen = urlImagen;
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}

	/**
	 * @return the numeroTotalPaginas
	 */
	public String getNumeroTotalPaginas() {
		return numeroTotalPaginas;
	}

	/**
	 * @param numeroTotalPaginas the numeroTotalPaginas to set
	 */
	@JsonSetter("PNUMPAG")
	public void setNumeroTotalPaginas(String numeroTotalPaginas) {
		this.numeroTotalPaginas = numeroTotalPaginas;
	}

	/**
	 * @return the usuarioGenerico
	 */
	public String getUsuarioGenerico() {
		return usuarioGenerico;
	}

	/**
	 * @param usuarioGenerico the usuarioGenerico to set
	 */
	@JsonSetter("PUSUEJE")
	public void setUsuarioGenerico(String usuarioGenerico) {
		this.usuarioGenerico = usuarioGenerico;
	}

	/**
	 * @return the codigoError
	 */
	public String getCodigoError() {
		return codigoError;
	}

	/**
	 * @param codigoError the codigoError to set
	 */
	@JsonSetter("PCODERROR")
	public void setCodigoError(String codigoError) {
		this.codigoError = codigoError;
	}

	/**
	 * @return the descripcionError
	 */
	public String getDescripcionError() {
		return descripcionError;
	}

	/**
	 * @param descripcionError the descripcionError to set
	 */
	@JsonSetter("PDESERROR")
	public void setDescripcionError(String descripcionError) {
		this.descripcionError = descripcionError;
	}

	/**
	 * @return the fechaError
	 */
	public String getFechaError() {
		return fechaError;
	}

	/**
	 * @param fechaError the fechaError to set
	 */
	@JsonSetter("PFECERROR")
	public void setFechaError(String fechaError) {
		this.fechaError = fechaError;
	}

	/**
	 * @return the horaError
	 */
	public String getHoraError() {
		return horaError;
	}

	/**
	 * @param horaError the horaError to set
	 */
	@JsonSetter("PHORERROR")
	public void setHoraError(String horaError) {
		this.horaError = horaError;
	}

	/**
	 * @return the urlImagen
	 */
	public String getUrlImagen() {
		return urlImagen;
	}

	/**
	 * @param urlImagen the urlImagen to set
	 */
	@JsonSetter("PURLCONTR")
	public void setUrlImagen(String urlImagen) {
		this.urlImagen = urlImagen;
	}

	/**
	 * @return the listaDiferidosAbonar
	 */
	public List<ConsultarBcnams062Salida> getListaDiferidosAbonar() {
		return listaDiferidosAbonar;
	}

	/**
	 * @param listaDiferidosAbonar the listaDiferidosAbonar to set
	 */
	@JsonSetter("PLISTARDIF")
	public void setListaDiferidosAbonar(List<ConsultarBcnams062Salida> listaDiferidosAbonar) {
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultar/model/ConsultarBcnams062.java`

**Size**: 9,824 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultar.model;

import java.io.Serializable;
import java.math.BigDecimal;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ConsultarBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -5381696520825655997L;
	
	private String nombreProducto;
	  private String tipoTarjeta;
	  private String numeroTarjetaEnmascarada;
	  private String numeroTarjetaEnmascaradaBandera;
	  private String nombreTarjeta;
	  private String nombreEstablecimiento;
	  private BigDecimal valorTotalDiferido;
	  private BigDecimal valorCuota;
	  private BigDecimal numeroCuotasPendientes;
	  private BigDecimal numeroTotalCuotas;
	  private BigDecimal saldoPendienteFecha;
	  private BigDecimal numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private BigDecimal numeroBoleta;
	  private BigDecimal numeroRecap;
	  private BigDecimal numeroVale;
	  private BigDecimal fechaVale;
	  private BigDecimal codigoAjuste; 
	  private BigDecimal codigoMoneda;
	  private String tipoDiferido;
	  private BigDecimal codigoUnico;
	  private BigDecimal saldoPendiente;
	  
	//Constructor_Vacio  
	public ConsultarBcnams062() {
		super();

	}
	
	//Constructor_Campos
	public ConsultarBcnams062(String nombreProducto, String tipoTarjeta, String numeroTarjetaEnmascarada,
			String numeroTarjetaEnmascaradaBandera, String nombreTarjeta, String nombreEstablecimiento,
			BigDecimal valorTotalDiferido, BigDecimal valorCuota, BigDecimal numeroCuotasPendientes,
			BigDecimal numeroTotalCuotas, BigDecimal saldoPendienteFecha,
			BigDecimal numeroTarjetaDiferido, String codigoEstablecimiento, BigDecimal numeroBoleta,
			BigDecimal numeroRecap, BigDecimal numeroVale, BigDecimal fechaVale, BigDecimal codigoAjuste,
			BigDecimal codigoMoneda, String tipoDiferido, BigDecimal codigoUnico, BigDecimal saldoPendiente) {
		super();
		this.nombreProducto = nombreProducto;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjetaEnmascarada = numeroTarjetaEnmascarada;
		this.numeroTarjetaEnmascaradaBandera = numeroTarjetaEnmascaradaBandera;
		this.nombreTarjeta = nombreTarjeta;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.valorTotalDiferido = valorTotalDiferido;
		this.valorCuota = valorCuota;
		this.numeroCuotasPendientes = numeroCuotasPendientes;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
	}
	
	/**
	 * @return the nombreProducto
	 */
	public String getNombreProducto() {
		return nombreProducto;
	}
	/**
	 * @param nombreProducto the nombreProducto to set
	 */
	@JsonSetter("PNOMPROD")
	public void setNombreProducto(String nombreProducto) {
		this.nombreProducto = nombreProducto;
	}
	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}
	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	@JsonSetter("PTIPOTARJE")
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}
	/**
	 * @return the numeroTarjetaEnmascarada
	 */
	public String getNumeroTarjetaEnmascarada() {
		return numeroTarjetaEnmascarada;
	}
	/**
	 * @param numeroTarjetaEnmascarada the numeroTarjetaEnmascarada to set
	 */
	@JsonSetter("PNUMTARE")
	public void setNumeroTarjetaEnmascarada(String numeroTarjetaEnmascarada) {
		this.numeroTarjetaEnmascarada = numeroTarjetaEnmascarada;
	}
	/**
	 * @return the numeroTarjetaEnmascaradaBandera
	 */
	public String getNumeroTarjetaEnmascaradaBandera() {
		return numeroTarjetaEnmascaradaBandera;
	}
	/**
	 * @param numeroTarjetaEnmascaradaBandera the numeroTarjetaEnmascaradaBandera to set
	 */
	@JsonSetter("PNUMTAROP")
	public void setNumeroTarjetaEnmascaradaBandera(String numeroTarjetaEnmascaradaBandera) {
		this.numeroTarjetaEnmascaradaBandera = numeroTarjetaEnmascaradaBandera;
	}
	/**
	 * @return the nombreTarjeta
	 */
	public String getNombreTarjeta() {
		return nombreTarjeta;
	}
	/**
	 * @param nombreTarjeta the nombreTarjeta to set
	 */
	@JsonSetter("PNOMTARJ")
	public void setNombreTarjeta(String nombreTarjeta) {
		this.nombreTarjeta = nombreTarjeta;
	}
	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}
	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	@JsonSetter("PNOMEST")
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}
	/**
	 * @return the valorTotalDiferido
	 */
	public BigDecimal getValorTotalDiferido() {
		return valorTotalDiferido;
	}
	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	@JsonSetter("PVALDIF")
	public void setValorTotalDiferido(BigDecimal valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}
	/**
	 * @return the valorCuota
	 */
	public BigDecimal getValorCuota() {
		return valorCuota;
	}
	/**
	 * @param valorCuota the valorCuota to set
	 */
	@JsonSetter("PVALCUO")
	public void setValorCuota(BigDecimal valorCuota) {
		this.valorCuota = valorCuota;
	}
	/**
	 * @return the numeroCuotasPendientes
	 */
	public BigDecimal getNumeroCuotasPendientes() {
		return numeroCuotasPendientes;
	}
	/**
	 * @param numeroCuotasPendientes the numeroCuotasPendientes to set
	 */
	@JsonSetter("PCUOPEN")
	public void setNumeroCuotasPendientes(BigDecimal numeroCuotasPendientes) {
		this.numeroCuotasPendientes = numeroCuotasPendientes;
	}
	/**
	 * @return the numeroTotalCuotas
	 */
	public BigDecimal getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}
	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	@JsonSetter("PCUOTOT")
	public void setNumeroTotalCuotas(BigDecimal numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}
	/**
	 * @return the saldoPendienteFecha
	 */
	public BigDecimal getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}
	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	@JsonSetter("PSALDOP")
	public void setSaldoPendienteFecha(BigDecimal saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}
	/**
	 * @return the numeroTarjetaDiferido
	 */
	public BigDecimal getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}
	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	@JsonSetter("PTARJDIF")
	public void setNumeroTarjetaDiferido(BigDecimal numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}
	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}
	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	@JsonSetter("PCODEST")
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}
	/**
	 * @return the numeroBoleta
	 */
	public BigDecimal getNumeroBoleta() {
		return numeroBoleta;
	}
	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	@JsonSetter("PNUMBOL")
	public void setNumeroBoleta(BigDecimal numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}
	/**
	 * @return the numeroRecap
	 */
	public BigDecimal getNumeroRecap() {
		return numeroRecap;
	}
	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	@JsonSetter("PNUMREC")
	public void setNumeroRecap(BigDecimal numeroRecap) {
		this.numeroRecap = numeroRecap;
	}
	/**
	 * @return the numeroVale
	 */
	public BigDecimal getNumeroVale() {
		return numeroVale;
	}
	/**
	 * @param numeroVale the numeroVale to set
	 */
	@JsonSetter("PNUMVAL")
	public void setNumeroVale(BigDecimal numeroVale) {
		this.numeroVale = numeroVale;
	}
	/**
	 * @return the fechaVale
	 */
	public BigDecimal getFechaVale() {
		return fechaVale;
	}
	/**
	 * @param fechaVale the fechaVale to set
	 */
	@JsonSetter("PFECVAL")
	public void setFechaVale(BigDecimal fechaVale) {
		this.fechaVale = fechaVale;
	}
	/**
	 * @return the codigoAjuste
	 */
	public BigDecimal getCodigoAjuste() {
		return codigoAjuste;
	}
	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	@JsonSetter("PCODAJU")
	public void setCodigoAjuste(BigDecimal codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}
	/**
	 * @return the codigoMoneda
	 */
	public BigDecimal getCodigoMoneda() {
		return codigoMoneda;
	}
	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	@JsonSetter("PMONEDA")
	public void setCodigoMoneda(BigDecimal codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}
	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}
	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	@JsonSetter("PTIPDIF")
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}
	/**
	 * @return the codigoUnico
	 */
	public BigDecimal getCodigoUnico() {
		return codigoUnico;
	}
	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	@JsonSetter("PCODUNI")
	public void setCodigoUnico(BigDecimal codigoUnico) {
		this.codigoUnico = codigoUnico;
	}
	/**
	 * @return the saldoPendiente
	 */
	public BigDecimal getSaldoPendiente() {
		return saldoPendiente;
	}
	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	@JsonSetter("PSALPEN")
	public void setSaldoPendiente(BigDecimal saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultar/model/ConsultarBcnams062Salida.java`

**Size**: 1,026 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultar.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ConsultarBcnams062Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -6954517650140864682L;

	private ConsultarBcnams062 consultarBcnams062;

	//Constructor_Vacio
	public ConsultarBcnams062Salida() {
		super();
	}

	//Constructor_Campos
	public ConsultarBcnams062Salida(ConsultarBcnams062 consultarBcnams062) {
		super();
		this.consultarBcnams062 = consultarBcnams062;
	}

	/**
	 * @return the consultarBcnams062
	 */
	public ConsultarBcnams062 getConsultarBcnams062() {
		return consultarBcnams062;
	}

	/**
	 * @param consultarBcnams062 the consultarBcnams062 to set
	 */
	@JsonSetter("PLISTARDIF")
	public void setConsultarBcnams062(ConsultarBcnams062 consultarBcnams062) {
		this.consultarBcnams062 = consultarBcnams062;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultar/model/DinBodyRequestConsultarBcnams062.java`

**Size**: 1,166 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultar.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyRequestConsultarBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 2595898352609643737L;
	
	private Bcnams062ConsultarEntrada bcnams062ConsultarEntrada;

	//Constructor_Vacio
	public DinBodyRequestConsultarBcnams062() {
		super();
	}

	//Constructor_Campos
	public DinBodyRequestConsultarBcnams062(Bcnams062ConsultarEntrada bcnams062ConsultarEntrada) {
		super();
		this.bcnams062ConsultarEntrada = bcnams062ConsultarEntrada;
	}

	/**
	 * @return the bcnams062ConsultarEntrada
	 */
	public Bcnams062ConsultarEntrada getBcnams062ConsultarEntrada() {
		return bcnams062ConsultarEntrada;
	}

	/**
	 * @param bcnams062ConsultarEntrada the bcnams062ConsultarEntrada to set
	 */
	@JsonSetter("INPUTDS")
	public void setBcnams062ConsultarEntrada(Bcnams062ConsultarEntrada bcnams062ConsultarEntrada) {
		this.bcnams062ConsultarEntrada = bcnams062ConsultarEntrada;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultar/model/DinBodyResponseConsultarBcnams062.java`

**Size**: 1,155 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultar.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseConsultarBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -4171899316264652898L;
	
	private Bcnams062ConsultarSalida bcnams062ConsultarSalida;

	//Constructor_Vacio
	public DinBodyResponseConsultarBcnams062() {
		super();
	}
	
	//Constructor_Campos
	public DinBodyResponseConsultarBcnams062(Bcnams062ConsultarSalida bcnams062ConsultarSalida) {
		super();
		this.bcnams062ConsultarSalida = bcnams062ConsultarSalida;
	}

	/**
	 * @return the bcnams062ConsultarSalida
	 */
	public Bcnams062ConsultarSalida getBcnams062ConsultarSalida() {
		return bcnams062ConsultarSalida;
	}

	/**
	 * @param bcnams062ConsultarSalida the bcnams062ConsultarSalida to set
	 */
	@JsonSetter("OUTPUTDS")
	public void setBcnams062ConsultarSalida(Bcnams062ConsultarSalida bcnams062ConsultarSalida) {
		this.bcnams062ConsultarSalida = bcnams062ConsultarSalida;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/crearcaso/model/DinBodyRequestCreaCasoPS.java`

**Size**: 3,787 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.crearcaso.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyRequestCreaCasoPS implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 6063338763438443036L;
	
	private String numeroDocumento;
	private String numeroCuenta;
	private String numeroTarjeta;
	private String estadoCaso;
	private String codigoTransaccion;
	private String descripcionMensaje;
	private String codigoAplicacion;
	private String tipoDocumento;
	private String tipoTransaccion;
	
	//Constructor_Vacio
	public DinBodyRequestCreaCasoPS() {
		super();
	}
	
	//Constructor_Campos
	public DinBodyRequestCreaCasoPS(String numeroDocumento, String numeroCuenta, String numeroTarjeta,
			String estadoCaso, String codigoTransaccion, String descripcionMensaje, String codigoAplicacion,
			String tipoDocumento, String tipoTransaccion) {
		super();
		this.numeroDocumento = numeroDocumento;
		this.numeroCuenta = numeroCuenta;
		this.numeroTarjeta = numeroTarjeta;
		this.estadoCaso = estadoCaso;
		this.codigoTransaccion = codigoTransaccion;
		this.descripcionMensaje = descripcionMensaje;
		this.codigoAplicacion = codigoAplicacion;
		this.tipoDocumento = tipoDocumento;
		this.tipoTransaccion = tipoTransaccion;
	}
	/**
	 * @return the numeroDocumento
	 */
	public String getNumeroDocumento() {
		return numeroDocumento;
	}
	/**
	 * @param numeroDocumento the numeroDocumento to set
	 */
	public void setNumeroDocumento(String numeroDocumento) {
		this.numeroDocumento = numeroDocumento;
	}
	/**
	 * @return the numeroCuenta
	 */
	public String getNumeroCuenta() {
		return numeroCuenta;
	}
	/**
	 * @param numeroCuenta the numeroCuenta to set
	 */
	public void setNumeroCuenta(String numeroCuenta) {
		this.numeroCuenta = numeroCuenta;
	}
	/**
	 * @return the numeroTarjeta
	 */
	public String getNumeroTarjeta() {
		return numeroTarjeta;
	}
	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	public void setNumeroTarjeta(String numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}
	/**
	 * @return the estadoCaso
	 */
	public String getEstadoCaso() {
		return estadoCaso;
	}
	/**
	 * @param estadoCaso the estadoCaso to set
	 */
	public void setEstadoCaso(String estadoCaso) {
		this.estadoCaso = estadoCaso;
	}
	/**
	 * @return the codigoTransaccion
	 */
	public String getCodigoTransaccion() {
		return codigoTransaccion;
	}
	/**
	 * @param codigoTransaccion the codigoTransaccion to set
	 */
	public void setCodigoTransaccion(String codigoTransaccion) {
		this.codigoTransaccion = codigoTransaccion;
	}
	/**
	 * @return the descripcionMensaje
	 */
	public String getDescripcionMensaje() {
		return descripcionMensaje;
	}
	/**
	 * @param descripcionMensaje the descripcionMensaje to set
	 */
	public void setDescripcionMensaje(String descripcionMensaje) {
		this.descripcionMensaje = descripcionMensaje;
	}
	/**
	 * @return the codigoAplicacion
	 */
	public String getCodigoAplicacion() {
		return codigoAplicacion;
	}
	/**
	 * @param codigoAplicacion the codigoAplicacion to set
	 */
	public void setCodigoAplicacion(String codigoAplicacion) {
		this.codigoAplicacion = codigoAplicacion;
	}
	/**
	 * @return the tipoDocumento
	 */
	public String getTipoDocumento() {
		return tipoDocumento;
	}
	/**
	 * @param tipoDocumento the tipoDocumento to set
	 */
	public void setTipoDocumento(String tipoDocumento) {
		this.tipoDocumento = tipoDocumento;
	}
	/**
	 * @return the tipoTransaccion
	 */
	public String getTipoTransaccion() {
		return tipoTransaccion;
	}
	/**
	 * @param tipoTransaccion the tipoTransaccion to set
	 */
	public void setTipoTransaccion(String tipoTransaccion) {
		this.tipoTransaccion = tipoTransaccion;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/criptografia/CifradoEntrada.java`

**Size**: 3,466 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.criptografia;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.criptografia.extensiones.ConfiguradorAplicacionCanalLlavePrivada;
import ec.com.dinersclub.criptografia.extensiones.ConfiguradorAplicacionCanalLlaveSimetrica;
import ec.com.dinersclub.criptografia.extensiones.ConfiguradorGenericoLlave;
import ec.com.dinersclub.criptografiaRSA.Rsa;
import ec.com.dinersclub.criptografiaRSA.interfaces.IRsa;
import ec.com.dinersclub.dddmodules.infrastructure.propiedades.ConfiguracionProperties;
import ec.com.dinersclub.encriptacion.Aes256;
import ec.com.dinersclub.encriptacion.IAes256;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;

@ApplicationScoped
public class CifradoEntrada {
	
	@Inject
	ConfiguracionProperties configuracionProperties;

	private final IAes256 iAes256;
	private final IRsa iRsa;
	private final ConfiguradorGenericoLlave confGenerico;
	private final ConfiguradorAplicacionCanalLlavePrivada confAplicacionCanalLlavePrivada;
	private final ConfiguradorAplicacionCanalLlaveSimetrica confAplicacionCanalLlaveSimetrica;

	/**
	 * Constructor
	 */
	public CifradoEntrada() {
		iAes256 = new Aes256();
		iRsa = new Rsa();
		confGenerico = new ConfiguradorGenericoLlave();
		confAplicacionCanalLlavePrivada = new ConfiguradorAplicacionCanalLlavePrivada();
		confAplicacionCanalLlaveSimetrica = new ConfiguradorAplicacionCanalLlaveSimetrica();
	}
	
	/**
	 * Obtiene llave simetrica
	 */
	private String obtenerLlaveSimetrica() {


		try {

			return confGenerico.obtenerLlave("multicanalidad.llaveSimetrica");

		} catch (IllegalArgumentException ex) {
			throw new MicroservicioExcepcion(ex, "leer Llave multicanalidad.llaveSimetrica");
		}
	}
    

	/**
	 * Decifra los datos con llave simetrica
	 */
	public String decifrarDatos(String dato) {
		
		confGenerico.setRutaLlaves(configuracionProperties.getRutaLlavesAplicacionCanal());
		var llaveSimetrica = this.obtenerLlaveSimetrica();
		
		String datoEncriptado = "";
		try {
			
		 datoEncriptado = this.iAes256.descifrar(dato, llaveSimetrica);

		} catch (IllegalArgumentException ex) {
			throw new MicroservicioExcepcion(ex, "Cifrado de datos");
		}

		return datoEncriptado;
	}

	public String decifrarDatosV2(String dato, String canal, String aplicacion, String llaveSimetricaHeader) {

		confAplicacionCanalLlaveSimetrica.setRutaLlaves(configuracionProperties.getRutaLlavesAplicacionCanal());
		confAplicacionCanalLlavePrivada.setRutaLlaves(configuracionProperties.getRutaLlavesAplicacionCanal());

		var llaveSimetrica = this.decifrarLlaveSimetrica(canal, aplicacion, llaveSimetricaHeader);

		String datoEncriptado = "";
		try {

			datoEncriptado = this.iAes256.descifrar(dato, llaveSimetrica);

		} catch (IllegalArgumentException ex) {
			throw new MicroservicioExcepcion(ex, "Cifrado de datos");
		}

		return datoEncriptado;
	}

	private String decifrarLlaveSimetrica(String canal, String aplicacion, String llaveSimetricaHeader) {

		String rsaPrivada = null;

		try {

			rsaPrivada = confAplicacionCanalLlavePrivada.obtenerLlave(aplicacion, canal);

		} catch (IllegalArgumentException ex) {
			throw new MicroservicioExcepcion(ex, "Obtener llave privada");
		}

		try {

			return this.iRsa.descifrar(llaveSimetricaHeader, rsaPrivada);

		} catch (IllegalArgumentException ex) {
			throw new MicroservicioExcepcion(ex, "Cifrado de llave simétrica");
		}
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/criptografia/CifradoRespuesta.java`

**Size**: 1,577 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.criptografia;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.criptografia.extensiones.ConfiguradorGenericoLlave;
import ec.com.dinersclub.dddmodules.infrastructure.propiedades.ConfiguracionProperties;
import ec.com.dinersclub.encriptacion.Aes256;
import ec.com.dinersclub.encriptacion.IAes256;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;

@ApplicationScoped
public class CifradoRespuesta {

	@Inject
	ConfiguracionProperties valoresProperties;
	
	
	private final IAes256 iAes256;
	private final ConfiguradorGenericoLlave confGenerico;

	/**	
	 * Constructor
	 */
	public CifradoRespuesta() {
		iAes256 = new Aes256();
		confGenerico = new ConfiguradorGenericoLlave();
	}
	
	/**
	 * Obtiene llave simetrica
	 */
	private String obtenerLlaveSimetrica() {


		try {

			return confGenerico.obtenerLlave("multicanalidad.llaveSimetrica");

		} catch (IllegalArgumentException ex) {
			throw new MicroservicioExcepcion(ex, "leer Llave multicanalidad.llaveSimetrica");
		}
	}
    
	/**
	 * Cifra los datos con llave simetrica
	 */
	public String cifrarDatos(String dato) {
		
		confGenerico.setRutaLlaves(valoresProperties.getRutaLlavesAplicacionCanal());
		var llaveSimetrica = this.obtenerLlaveSimetrica();
		
		String datoEncriptado = "";
		try {
			
		 datoEncriptado = this.iAes256.cifrar(dato, llaveSimetrica);

		} catch (IllegalArgumentException ex) {
			throw new MicroservicioExcepcion(ex, "Cifrado de datos");
		}

		return datoEncriptado;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/events/crearcasops/CrearCasoPSManager.java`

**Size**: 1,047 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.events.crearcasops;

import javax.inject.Inject;
import javax.inject.Singleton;

import org.eclipse.microprofile.reactive.messaging.Channel;
import org.eclipse.microprofile.reactive.messaging.Emitter;

import ec.com.dinersclub.dddmodules.infrastructure.crearcaso.model.DinBodyRequestCreaCasoPS;
import ec.com.dinersclub.dto.RequestMs;

/**
 * @author Diners
 *
 */
@Singleton
public class CrearCasoPSManager {
	
	@Inject
    @Channel("crm-casos-crear-out")
    Emitter<RequestMs<DinBodyRequestCreaCasoPS>> creaCasoPSEmitter;

    public void publicar(RequestMs<DinBodyRequestCreaCasoPS> creaCasoPS) {

        if (!creaCasoPSEmitter.hasRequests()) {
            throw new IllegalStateException("Error al publicar en el AMQP");
        }

        creaCasoPSEmitter.send(creaCasoPS).whenComplete((success, failure) -> {

            if (failure != null) {
                throw new IllegalStateException("Error al publicar en el AMQP " + failure.getMessage());
            }
        });

    }

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/events/logs/LogManager.java`

**Size**: 853 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.events.logs;

import javax.inject.Inject;
import javax.inject.Singleton;

import org.eclipse.microprofile.reactive.messaging.Channel;
import org.eclipse.microprofile.reactive.messaging.Emitter;

import ec.com.dinersclub.logs.entidades.MensajeLog;
import ec.com.dinersclub.logs.interfaces.ILogManager;

@Singleton
public class LogManager implements ILogManager {

	@Inject
	@Channel("audit-out")
	Emitter<MensajeLog> logsEmisor;

	@Override
	public void publicar(MensajeLog mensajeLog) {

		if (!logsEmisor.hasRequests()) {
			throw new IllegalStateException("Error al publicar en el AMQP");
		}

		logsEmisor.send(mensajeLog).whenComplete((success, failure) -> {

			if (failure != null) {
				throw new IllegalStateException("Error al publicar en el AMQP " + failure.getMessage());
			}
		});

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/events/notificar/NotificarAbonoManager.java`

**Size**: 1,095 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.events.notificar;

import javax.inject.Inject;
import javax.inject.Singleton;

import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import org.eclipse.microprofile.reactive.messaging.Channel;
import org.eclipse.microprofile.reactive.messaging.Emitter;

import ec.com.dinersclub.dto.RequestMs;

/**
 * @author Diners
 *
 */
@Singleton
public class NotificarAbonoManager {
	
	@Inject
    @Channel("notificacion-abonos-out")
    Emitter<RequestMs<DinBodyRequestGenerarAbono>> notificarPrecancelacionEmitter;

    public void publicar(RequestMs<DinBodyRequestGenerarAbono> notificarAbono) {

        if (!notificarPrecancelacionEmitter.hasRequests()) {
            throw new IllegalStateException("Error al publicar en el AMQP");
        }

        notificarPrecancelacionEmitter.send(notificarAbono).whenComplete((success, failure) -> {

            if (failure != null) {
                throw new IllegalStateException("Error al publicar en el AMQP " + failure.getMessage());
            }
        });

    }

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/events/reverso/IReversoT24.java`

**Size**: 163 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.events.reverso;

public interface IReversoT24 {

	public void publicar(ReversoT24Request reversoT24Request);
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/events/reverso/ReversoT24Manager.java`

**Size**: 835 characters

```java
/**
 * 
 */
package ec.com.dinersclub.dddmodules.infrastructure.events.reverso;

import org.eclipse.microprofile.reactive.messaging.Channel;
import org.eclipse.microprofile.reactive.messaging.Emitter;

import javax.inject.Inject;
import javax.inject.Singleton;

/**
 * @author Diners
 *
 */
@Singleton
public class ReversoT24Manager implements IReversoT24 {

	@Inject
	@Channel("reverso-t24-pago-out")
	Emitter<ReversoT24Request> logsEmisor;

	@Override
	public void publicar(ReversoT24Request reversoT24Request) {

		if (!logsEmisor.hasRequests()) {
			throw new IllegalStateException("Error al publicar en el AMQP");
		}

		logsEmisor.send(reversoT24Request).whenComplete((success, failure) -> {
			if (failure != null) {
				throw new IllegalStateException("Error al publicar en el AMQP " + failure.getMessage());
			}
		});

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/events/reverso/ReversoT24Request.java`

**Size**: 1,357 characters

```java
/**
 * 
 */
package ec.com.dinersclub.dddmodules.infrastructure.events.reverso;

import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;

/**
 * @author Diners
 *
 */
@RegisterForReflection
public class ReversoT24Request implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -2274969973950357692L;
	/**
	 * 
	 */


	private String idReferencia;
	private String origenReverso;
	private String usuario;
	private String uuid;
	
	public ReversoT24Request() {
		// TODO Auto-generated constructor stub
	}

	
	public ReversoT24Request(String idReferencia, String origenReverso, String usuario, String uuid) {
		super();
		this.idReferencia = idReferencia;
		this.origenReverso = origenReverso;
		this.usuario = usuario;
		this.uuid = uuid;
	}


	public String getIdReferencia() {
		return idReferencia;
	}

	public void setIdReferencia(String idReferencia) {
		this.idReferencia = idReferencia;
	}

	public String getOrigenReverso() {
		return origenReverso;
	}

	public void setOrigenReverso(String origenReverso) {
		this.origenReverso = origenReverso;
	}

	public String getUsuario() {
		return usuario;
	}

	public void setUsuario(String usuario) {
		this.usuario = usuario;
	}

	public String getUuid() {
		return uuid;
	}

	public void setUuid(String uuid) {
		this.uuid = uuid;
	}




}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/extensiones/RequestBanredExt.java`

**Size**: 334 characters

```java
/**
 * 
 */
package ec.com.dinersclub.dddmodules.infrastructure.extensiones;

/**
 * @author Diners
 *
 *
 */
public class RequestBanredExt {

	public static String obtenerFechaTarjeta(String horaTransaccion) {
		String[] partesFecha = horaTransaccion.split("T");
		horaTransaccion = partesFecha[0];

		return horaTransaccion;
	}

}


```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/extensiones/UtilitariosExt.java`

**Size**: 1,558 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.extensiones;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;

import ec.com.dinersclub.excepciones.MicroservicioExcepcion;

public class UtilitariosExt {
	
	//Constructor_Vacio
			public UtilitariosExt() {
					
				}
			
			//Convertir_Objeto a String
			public static String convertirObjetToString(Object conectorRestEntrada) {
				ObjectMapper objectMapper = new ObjectMapper();
				String jsonIn = "";
				try {
					return objectMapper.writeValueAsString(conectorRestEntrada);
				} catch (JsonProcessingException e) {
					return jsonIn;
				}
			}
			
			//Validar_valores_Nulos_Blancos	
			public static String validarNulosString(String valor) {

				if (valor == null) {
					return "";
				}

				if (valor.isBlank()) {
					return "";
				}

				return valor.trim();
			}

			//Convertir_Objeto a JSON
			public static String toJson(Object object) {
				ObjectMapper objectMapper = new ObjectMapper();

				try {
					return objectMapper.writeValueAsString(object);
				} catch (JsonProcessingException ex) {
					throw new MicroservicioExcepcion(ex, "Convertir Objeto a Json");
				}
			}
			
			//Padding_Espacios_Derecha
			public static String padRightEspacios(String s, int tamano) {
		        return String.format("%-" + tamano + "s", s);
		    }
			
			//Padding_ceros_Derecha
			public static String padRightCeros(String s, int tamano) {
		        return String.format("%0" + tamano + "d", Integer.parseInt(s));
		    }

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/generar/model/Bcnams062GenerarEntrada.java`

**Size**: 3,773 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.generar.model;

import java.io.Serializable;
import java.math.BigDecimal;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Bcnams062GenerarEntrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 4019067359935044692L;
	
	 private String entidad;
	 private String marca;
	 private String tipoTarjeta;
	 private BigDecimal numeroTarjeta;
	 private String numeroIdentificacion;
	 private String usuarioGenerico;
	 private String usuarioBiometrico;
	 private List<DiferidosAbonoGenerarEntrada> listaDiferidosAbonar;
	
	 //Constructor_Vacio
	 public Bcnams062GenerarEntrada() {
		super();
	}
	 
	//Constructor_Campos 
	public Bcnams062GenerarEntrada(String entidad, String marca, String tipoTarjeta, BigDecimal numeroTarjeta,
			String numeroIdentificacion, String usuarioGenerico, String usuarioBiometrico,
			List<DiferidosAbonoGenerarEntrada> listaDiferidosAbonar) {
		super();
		this.entidad = entidad;
		this.marca = marca;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjeta = numeroTarjeta;
		this.numeroIdentificacion = numeroIdentificacion;
		this.usuarioGenerico = usuarioGenerico;
		this.usuarioBiometrico = usuarioBiometrico;
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}
	
	/**
	 * @return the entidad
	 */
	public String getEntidad() {
		return entidad;
	}
	/**
	 * @param entidad the entidad to set
	 */
	@JsonSetter("PENTIDAD")
	public void setEntidad(String entidad) {
		this.entidad = entidad;
	}
	/**
	 * @return the marca
	 */
	public String getMarca() {
		return marca;
	}
	/**
	 * @param marca the marca to set
	 */
	@JsonSetter("PMARCA")
	public void setMarca(String marca) {
		this.marca = marca;
	}
	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}
	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	@JsonSetter("PTIPTAR")
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}
	/**
	 * @return the numeroTarjeta
	 */
	public BigDecimal getNumeroTarjeta() {
		return numeroTarjeta;
	}
	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	@JsonSetter("PNUMTARJ")
	public void setNumeroTarjeta(BigDecimal numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}
	/**
	 * @return the numeroIdentificacion
	 */
	public String getNumeroIdentificacion() {
		return numeroIdentificacion;
	}
	/**
	 * @param numeroIdentificacion the numeroIdentificacion to set
	 */
	@JsonSetter("PIDENTI")
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}
	/**
	 * @return the usuarioGenerico
	 */
	public String getUsuarioGenerico() {
		return usuarioGenerico;
	}
	/**
	 * @param usuarioGenerico the usuarioGenerico to set
	 */
	@JsonSetter("PUSUEJE")
	public void setUsuarioGenerico(String usuarioGenerico) {
		this.usuarioGenerico = usuarioGenerico;
	}
	/**
	 * @return the usuarioBiometrico
	 */
	public String getUsuarioBiometrico() {
		return usuarioBiometrico;
	}
	/**
	 * @param usuarioBiometrico the usuarioBiometrico to set
	 */
	@JsonSetter("PUSUBIO")
	public void setUsuarioBiometrico(String usuarioBiometrico) {
		this.usuarioBiometrico = usuarioBiometrico;
	}

	/**
	 * @return the listaDiferidosAbonar
	 */
	public List<DiferidosAbonoGenerarEntrada> getListaDiferidosAbonar() {
		return listaDiferidosAbonar;
	}

	/**
	 * @param listaDiferidosAbonar the listaDiferidosAbonar to set
	 */
	@JsonSetter("PLISTADIF")
	public void setListaDiferidosAbonar(List<DiferidosAbonoGenerarEntrada> listaDiferidosAbonar) {
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/generar/model/Bcnams062GenerarSalida.java`

**Size**: 2,488 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.generar.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Bcnams062GenerarSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 180499496015628809L;
	
	 private List<GenerarBcnams062Salida> listaDiferidosAbonar; 
	 private String codigoTransaccion;
	 private String descripcionEstado;
	 private String fecha;
	 private String hora;
	 
	//Constructor_Vacio 
	public Bcnams062GenerarSalida() {
		super();
	}

	public Bcnams062GenerarSalida(List<GenerarBcnams062Salida> listaDiferidosAbonar, String codigoTransaccion,
			String descripcionEstado, String fecha, String hora) {
		super();
		this.listaDiferidosAbonar = listaDiferidosAbonar;
		this.codigoTransaccion = codigoTransaccion;
		this.descripcionEstado = descripcionEstado;
		this.fecha = fecha;
		this.hora = hora;
	}

	/**
	 * @return the listaDiferidosAbonar
	 */
	public List<GenerarBcnams062Salida> getListaDiferidosAbonar() {
		return listaDiferidosAbonar;
	}

	/**
	 * @param listaDiferidosAbonar the listaDiferidosAbonar to set
	 */
	@JsonSetter("OUTLISTADIF")
	public void setListaDiferidosAbonar(List<GenerarBcnams062Salida> listaDiferidosAbonar) {
		this.listaDiferidosAbonar = listaDiferidosAbonar;
	}

	/**
	 * @return the codigoTransaccion
	 */
	public String getCodigoTransaccion() {
		return codigoTransaccion;
	}

	/**
	 * @param codigoTransaccion the codigoTransaccion to set
	 */
	@JsonSetter("PCODERROR")
	public void setCodigoTransaccion(String codigoTransaccion) {
		this.codigoTransaccion = codigoTransaccion;
	}

	/**
	 * @return the descripcionEstado
	 */
	public String getDescripcionEstado() {
		return descripcionEstado;
	}

	/**
	 * @param descripcionEstado the descripcionEstado to set
	 */
	@JsonSetter("PDESERROR")
	public void setDescripcionEstado(String descripcionEstado) {
		this.descripcionEstado = descripcionEstado;
	}

	/**
	 * @return the fecha
	 */
	public String getFecha() {
		return fecha;
	}

	/**
	 * @param fecha the fecha to set
	 */
	@JsonSetter("PFECERROR")
	public void setFecha(String fecha) {
		this.fecha = fecha;
	}

	/**
	 * @return the hora
	 */
	public String getHora() {
		return hora;
	}

	/**
	 * @param hora the hora to set
	 */
	@JsonSetter("PHORERROR")
	public void setHora(String hora) {
		this.hora = hora;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/generar/model/DiferidosAbonoGenerarEntrada.java`

**Size**: 8,812 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.generar.model;

import java.io.Serializable;
import java.math.BigDecimal;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DiferidosAbonoGenerarEntrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 7264062916326464921L;
	
	  private BigDecimal numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private String nombreEstablecimiento;
	  private BigDecimal numeroBoleta;
	  private BigDecimal numeroRecap;
	  private BigDecimal numeroVale;
	  private BigDecimal fechaVale;
	  private BigDecimal codigoAjuste;
	  private BigDecimal montoAbono;
	  private BigDecimal valorTotalDiferido;
	  private BigDecimal saldoPendienteFecha;
	  private BigDecimal valorCuota;
	  private BigDecimal numeroCuotaPendiente;
	  private BigDecimal numeroTotalCuotas;
	  private BigDecimal codigoMoneda;
	  private String tipoDiferido;
	  private BigDecimal codigoUnico;
	  private BigDecimal saldoPendiente;
	  private BigDecimal saldoPendienteAbono;
	  private BigDecimal valorCuotaAbono;
	  
	//Constructor_Vacio
	public DiferidosAbonoGenerarEntrada() {
		super();
	}
	
	//Constructor_Campos
	public DiferidosAbonoGenerarEntrada(BigDecimal numeroTarjetaDiferido, String codigoEstablecimiento,
			String nombreEstablecimiento, BigDecimal numeroBoleta, BigDecimal numeroRecap, BigDecimal numeroVale,
			BigDecimal fechaVale, BigDecimal codigoAjuste, BigDecimal montoAbono, BigDecimal valorTotalDiferido,
			BigDecimal saldoPendienteFecha, BigDecimal valorCuota, BigDecimal numeroCuotaPendiente,
			BigDecimal numeroTotalCuotas, BigDecimal codigoMoneda, String tipoDiferido, BigDecimal codigoUnico,
			BigDecimal saldoPendiente, BigDecimal saldoPendienteAbono, BigDecimal valorCuotaAbono) {
		super();
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.montoAbono = montoAbono;
		this.valorTotalDiferido = valorTotalDiferido;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.valorCuota = valorCuota;
		this.numeroCuotaPendiente = numeroCuotaPendiente;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
		this.saldoPendienteAbono = saldoPendienteAbono;
		this.valorCuotaAbono = valorCuotaAbono;
	}
	/**
	 * @return the numeroTarjetaDiferido
	 */
	public BigDecimal getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}
	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	@JsonSetter("PTARJDIF")
	public void setNumeroTarjetaDiferido(BigDecimal numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}
	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}
	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	@JsonSetter("PCODEST")
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}
	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}
	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	@JsonSetter("PNOMEST")
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}
	/**
	 * @return the numeroBoleta
	 */
	public BigDecimal getNumeroBoleta() {
		return numeroBoleta;
	}
	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	@JsonSetter("PNUMBOL")
	public void setNumeroBoleta(BigDecimal numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}
	/**
	 * @return the numeroRecap
	 */
	public BigDecimal getNumeroRecap() {
		return numeroRecap;
	}
	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	@JsonSetter("PNUMREC")
	public void setNumeroRecap(BigDecimal numeroRecap) {
		this.numeroRecap = numeroRecap;
	}
	/**
	 * @return the numeroVale
	 */
	public BigDecimal getNumeroVale() {
		return numeroVale;
	}
	/**
	 * @param numeroVale the numeroVale to set
	 */
	@JsonSetter("PNUMVAL")
	public void setNumeroVale(BigDecimal numeroVale) {
		this.numeroVale = numeroVale;
	}
	/**
	 * @return the fechaVale
	 */
	public BigDecimal getFechaVale() {
		return fechaVale;
	}
	/**
	 * @param fechaVale the fechaVale to set
	 */
	@JsonSetter("PFECVAL")
	public void setFechaVale(BigDecimal fechaVale) {
		this.fechaVale = fechaVale;
	}
	/**
	 * @return the codigoAjuste
	 */
	public BigDecimal getCodigoAjuste() {
		return codigoAjuste;
	}
	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	@JsonSetter("PCODAJU")
	public void setCodigoAjuste(BigDecimal codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}
	/**
	 * @return the montoAbono
	 */
	public BigDecimal getMontoAbono() {
		return montoAbono;
	}
	/**
	 * @param montoAbono the montoAbono to set
	 */
	@JsonSetter("PMONABO")
	public void setMontoAbono(BigDecimal montoAbono) {
		this.montoAbono = montoAbono;
	}
	/**
	 * @return the valorTotalDiferido
	 */
	public BigDecimal getValorTotalDiferido() {
		return valorTotalDiferido;
	}
	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	@JsonSetter("PVALDIF")
	public void setValorTotalDiferido(BigDecimal valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}
	/**
	 * @return the saldoPendienteFecha
	 */
	public BigDecimal getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}
	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	@JsonSetter("PSALDOP")
	public void setSaldoPendienteFecha(BigDecimal saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}
	/**
	 * @return the valorCuota
	 */
	public BigDecimal getValorCuota() {
		return valorCuota;
	}
	/**
	 * @param valorCuota the valorCuota to set
	 */
	@JsonSetter("PVALCUO")
	public void setValorCuota(BigDecimal valorCuota) {
		this.valorCuota = valorCuota;
	}
	/**
	 * @return the numeroCuotaPendiente
	 */
	public BigDecimal getNumeroCuotaPendiente() {
		return numeroCuotaPendiente;
	}
	/**
	 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
	 */
	@JsonSetter("PCUOPEN")
	public void setNumeroCuotaPendiente(BigDecimal numeroCuotaPendiente) {
		this.numeroCuotaPendiente = numeroCuotaPendiente;
	}
	/**
	 * @return the numeroTotalCuotas
	 */
	public BigDecimal getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}
	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	@JsonSetter("PCUOTOT")
	public void setNumeroTotalCuotas(BigDecimal numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}
	/**
	 * @return the codigoMoneda
	 */
	public BigDecimal getCodigoMoneda() {
		return codigoMoneda;
	}
	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	@JsonSetter("PMONEDA")
	public void setCodigoMoneda(BigDecimal codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}
	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}
	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	@JsonSetter("PTIPDIF")
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}
	/**
	 * @return the codigoUnico
	 */
	public BigDecimal getCodigoUnico() {
		return codigoUnico;
	}
	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	@JsonSetter("PCODUNI")
	public void setCodigoUnico(BigDecimal codigoUnico) {
		this.codigoUnico = codigoUnico;
	}
	/**
	 * @return the saldoPendiente
	 */
	public BigDecimal getSaldoPendiente() {
		return saldoPendiente;
	}
	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	@JsonSetter("PSALPEN")
	public void setSaldoPendiente(BigDecimal saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}
	/**
	 * @return the saldoPendienteAbono
	 */
	public BigDecimal getSaldoPendienteAbono() {
		return saldoPendienteAbono;
	}
	/**
	 * @param saldoPendienteAbono the saldoPendienteAbono to set
	 */
	@JsonSetter("PNSALDO")
	public void setSaldoPendienteAbono(BigDecimal saldoPendienteAbono) {
		this.saldoPendienteAbono = saldoPendienteAbono;
	}
	/**
	 * @return the valorCuotaAbono
	 */
	public BigDecimal getValorCuotaAbono() {
		return valorCuotaAbono;
	}
	/**
	 * @param valorCuotaAbono the valorCuotaAbono to set
	 */
	@JsonSetter("PNCUOTA")
	public void setValorCuotaAbono(BigDecimal valorCuotaAbono) {
		this.valorCuotaAbono = valorCuotaAbono;
	}
	
	
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/generar/model/DinBodyRequestGenerarBcnams062.java`

**Size**: 1,125 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.generar.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyRequestGenerarBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -4266948582253990826L;
	
	private Bcnams062GenerarEntrada bcnams062GenerarEntrada;

	//Constructor_Vacio
	public DinBodyRequestGenerarBcnams062() {
		super();
	}

	//Constructor_Campos
	public DinBodyRequestGenerarBcnams062(Bcnams062GenerarEntrada bcnams062GenerarEntrada) {
		super();
		this.bcnams062GenerarEntrada = bcnams062GenerarEntrada;
	}

	/**
	 * @return the bcnams062GenerarEntrada
	 */
	public Bcnams062GenerarEntrada getBcnams062GenerarEntrada() {
		return bcnams062GenerarEntrada;
	}

	/**
	 * @param bcnams062GenerarEntrada the bcnams062GenerarEntrada to set
	 */
	@JsonSetter("INPUTDS")
	public void setBcnams062GenerarEntrada(Bcnams062GenerarEntrada bcnams062GenerarEntrada) {
		this.bcnams062GenerarEntrada = bcnams062GenerarEntrada;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/generar/model/DinBodyResponseGenerarBcnams062.java`

**Size**: 1,112 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.generar.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseGenerarBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 8025088679462262380L;
	
	private Bcnams062GenerarSalida bcnams062GenerarSalida;

	//Constructor_Vacio
	public DinBodyResponseGenerarBcnams062() {
		super();
	}

	//Constructor_Campos
	public DinBodyResponseGenerarBcnams062(Bcnams062GenerarSalida bcnams062GenerarSalida) {
		super();
		this.bcnams062GenerarSalida = bcnams062GenerarSalida;
	}

	/**
	 * @return the bcnams062GenerarSalida
	 */
	public Bcnams062GenerarSalida getBcnams062GenerarSalida() {
		return bcnams062GenerarSalida;
	}

	/**
	 * @param bcnams062GenerarSalida the bcnams062GenerarSalida to set
	 */
	@JsonSetter("OUTPUTDS")
	public void setBcnams062GenerarSalida(Bcnams062GenerarSalida bcnams062GenerarSalida) {
		this.bcnams062GenerarSalida = bcnams062GenerarSalida;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/generar/model/GenerarBcnams062.java`

**Size**: 8,814 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.generar.model;

import java.io.Serializable;
import java.math.BigDecimal;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class GenerarBcnams062 implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 8805804424209418757L;
	
	  private BigDecimal numeroTarjetaDiferido;
	  private String codigoEstablecimiento;
	  private String nombreEstablecimiento;
	  private BigDecimal numeroBoleta;
	  private BigDecimal numeroRecap;
	  private BigDecimal numeroVale;
	  private BigDecimal fechaVale;
	  private BigDecimal codigoAjuste;
	  private BigDecimal montoAbono;
	  private BigDecimal valorTotalDiferido;
	  private BigDecimal saldoPendienteFecha;
	  private BigDecimal valorCuota;
	  private BigDecimal numeroCuotaPendiente;
	  private BigDecimal numeroTotalCuotas;
	  private BigDecimal codigoMoneda;
	  private String tipoDiferido;
	  private BigDecimal codigoUnico;
	  private BigDecimal saldoPendiente;
	  private BigDecimal saldoPendienteAbono;
	  private BigDecimal valorCuotaAbono;
	  
	//Constrcutor_Vacio
	public GenerarBcnams062() {
		super();
	}
	
	//Constructor_Campos
	public GenerarBcnams062(BigDecimal numeroTarjetaDiferido, String codigoEstablecimiento,
			String nombreEstablecimiento, BigDecimal numeroBoleta, BigDecimal numeroRecap, BigDecimal numeroVale,
			BigDecimal fechaVale, BigDecimal codigoAjuste, BigDecimal montoAbono, BigDecimal valorTotalDiferido,
			BigDecimal saldoPendienteFecha, BigDecimal valorCuota, BigDecimal numeroCuotaPendiente,
			BigDecimal numeroTotalCuotas, BigDecimal codigoMoneda, String tipoDiferido, BigDecimal codigoUnico,
			BigDecimal saldoPendiente, BigDecimal saldoPendienteAbono, BigDecimal valorCuotaAbono) {
		super();
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.montoAbono = montoAbono;
		this.valorTotalDiferido = valorTotalDiferido;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.valorCuota = valorCuota;
		this.numeroCuotaPendiente = numeroCuotaPendiente;
		this.numeroTotalCuotas = numeroTotalCuotas;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
		this.saldoPendienteAbono = saldoPendienteAbono;
		this.valorCuotaAbono = valorCuotaAbono;
	}



	/**
	 * @return the numeroTarjetaDiferido
	 */
	public BigDecimal getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}

	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	@JsonSetter("PTARJDIF")
	public void setNumeroTarjetaDiferido(BigDecimal numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}

	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}

	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	@JsonSetter("PCODEST")
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}

	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}

	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	@JsonSetter("PNOMEST")
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}

	/**
	 * @return the numeroBoleta
	 */
	public BigDecimal getNumeroBoleta() {
		return numeroBoleta;
	}

	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	@JsonSetter("PNUMBOL")
	public void setNumeroBoleta(BigDecimal numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}

	/**
	 * @return the numeroRecap
	 */
	public BigDecimal getNumeroRecap() {
		return numeroRecap;
	}

	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	@JsonSetter("PNUMREC")
	public void setNumeroRecap(BigDecimal numeroRecap) {
		this.numeroRecap = numeroRecap;
	}

	/**
	 * @return the numeroVale
	 */
	public BigDecimal getNumeroVale() {
		return numeroVale;
	}

	/**
	 * @param numeroVale the numeroVale to set
	 */
	@JsonSetter("PNUMVAL")
	public void setNumeroVale(BigDecimal numeroVale) {
		this.numeroVale = numeroVale;
	}

	/**
	 * @return the fechaVale
	 */
	public BigDecimal getFechaVale() {
		return fechaVale;
	}

	/**
	 * @param fechaVale the fechaVale to set
	 */
	@JsonSetter("PFECVAL")
	public void setFechaVale(BigDecimal fechaVale) {
		this.fechaVale = fechaVale;
	}

	/**
	 * @return the codigoAjuste
	 */
	public BigDecimal getCodigoAjuste() {
		return codigoAjuste;
	}

	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	@JsonSetter("PCODAJU")
	public void setCodigoAjuste(BigDecimal codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}

	/**
	 * @return the montoAbono
	 */
	public BigDecimal getMontoAbono() {
		return montoAbono;
	}

	/**
	 * @param montoAbono the montoAbono to set
	 */
	@JsonSetter("PMONABO")
	public void setMontoAbono(BigDecimal montoAbono) {
		this.montoAbono = montoAbono;
	}

	/**
	 * @return the valorTotalDiferido
	 */
	public BigDecimal getValorTotalDiferido() {
		return valorTotalDiferido;
	}

	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	@JsonSetter("PVALDIF")
	public void setValorTotalDiferido(BigDecimal valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}

	/**
	 * @return the saldoPendienteFecha
	 */
	public BigDecimal getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}

	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	@JsonSetter("PSALDOP")
	public void setSaldoPendienteFecha(BigDecimal saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}

	/**
	 * @return the valorCuota
	 */
	public BigDecimal getValorCuota() {
		return valorCuota;
	}

	/**
	 * @param valorCuota the valorCuota to set
	 */
	@JsonSetter("PVALCUO")
	public void setValorCuota(BigDecimal valorCuota) {
		this.valorCuota = valorCuota;
	}

	/**
	 * @return the numeroCuotaPendiente
	 */
	public BigDecimal getNumeroCuotaPendiente() {
		return numeroCuotaPendiente;
	}

	/**
	 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
	 */
	@JsonSetter("PCUOPEN")
	public void setNumeroCuotaPendiente(BigDecimal numeroCuotaPendiente) {
		this.numeroCuotaPendiente = numeroCuotaPendiente;
	}

	/**
	 * @return the numeroTotalCuotas
	 */
	public BigDecimal getNumeroTotalCuotas() {
		return numeroTotalCuotas;
	}

	/**
	 * @param numeroTotalCuotas the numeroTotalCuotas to set
	 */
	@JsonSetter("PCUOTOT")
	public void setNumeroTotalCuotas(BigDecimal numeroTotalCuotas) {
		this.numeroTotalCuotas = numeroTotalCuotas;
	}

	/**
	 * @return the codigoMoneda
	 */
	public BigDecimal getCodigoMoneda() {
		return codigoMoneda;
	}

	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	@JsonSetter("PMONEDA")
	public void setCodigoMoneda(BigDecimal codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}

	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}

	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	@JsonSetter("PTIPDIF")
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}

	/**
	 * @return the codigoUnico
	 */
	public BigDecimal getCodigoUnico() {
		return codigoUnico;
	}

	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	@JsonSetter("PCODUNI")
	public void setCodigoUnico(BigDecimal codigoUnico) {
		this.codigoUnico = codigoUnico;
	}

	/**
	 * @return the saldoPendiente
	 */
	public BigDecimal getSaldoPendiente() {
		return saldoPendiente;
	}

	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	@JsonSetter("PSALPEN")
	public void setSaldoPendiente(BigDecimal saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}

	/**
	 * @return the saldoPendienteAbono
	 */
	public BigDecimal getSaldoPendienteAbono() {
		return saldoPendienteAbono;
	}

	/**
	 * @param saldoPendienteAbono the saldoPendienteAbono to set
	 */
	@JsonSetter("PNSALDO")
	public void setSaldoPendienteAbono(BigDecimal saldoPendienteAbono) {
		this.saldoPendienteAbono = saldoPendienteAbono;
	}

	/**
	 * @return the valorCuotaAbono
	 */
	public BigDecimal getValorCuotaAbono() {
		return valorCuotaAbono;
	}

	/**
	 * @param valorCuotaAbono the valorCuotaAbono to set
	 */
	@JsonSetter("PNCUOTA")
	public void setValorCuotaAbono(BigDecimal valorCuotaAbono) {
		this.valorCuotaAbono = valorCuotaAbono;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/generar/model/GenerarBcnams062Salida.java`

**Size**: 985 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.generar.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class GenerarBcnams062Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 7325289816357817525L;
	
	private GenerarBcnams062 generarBcnams062;

	//Constrcutor_Vacio
	public GenerarBcnams062Salida() {
		super();
	}

	//Constrcutor_Campos
	public GenerarBcnams062Salida(GenerarBcnams062 generarBcnams062) {
		super();
		this.generarBcnams062 = generarBcnams062;
	}

	/**
	 * @return the generarBcnams062
	 */
	public GenerarBcnams062 getGenerarBcnams062() {
		return generarBcnams062;
	}

	/**
	 * @param generarBcnams062 the generarBcnams062 to set
	 */
	@JsonSetter("OUTLISTADIF")
	public void setGenerarBcnams062(GenerarBcnams062 generarBcnams062) {
		this.generarBcnams062 = generarBcnams062;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/notificar/model/DinBodyRequestNotificarAbono.java`

**Size**: 8,317 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.notificar.model;

import java.io.Serializable;
import java.util.List;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyRequestNotificarAbono implements Serializable {

	 /**
	 * 
	 */
	private static final long serialVersionUID = 8900844931306880333L;
	
	private String entidad;
	 private String marca;
	 private String tipoTarjeta;
	 private String numeroTarjeta;
	 private String numeroIdentificacion;
	 private String tipoIdentificacion;
	 private String usuarioGenerico;
	 private String usuarioBiometrico;
	 private String pagoBancoDiners;
	 private String numeroCuenta;
	 private String codigoConcepto;
	 private String descripcionConcepto;
	 private String detalleClienteFondos;
	 private String totalAPagar;
	 private String tipoCuenta;
	 private String nombreCliente;
	 private String codigoBanco;
	 private String pi;
	 private String montoTotalDebitarNoti;
	 private String codAplicacion;
	 private List<ListaDiferidoAbonoRequest> listaDiferidosPrecancelar;
	 
	//Constructor_Vacio 
	public DinBodyRequestNotificarAbono() {
		super();
	}
	
	//Constructor_Campos
	public DinBodyRequestNotificarAbono(String entidad, String marca, String tipoTarjeta, String numeroTarjeta,
			String numeroIdentificacion, String tipoIdentificacion, String usuarioGenerico, String usuarioBiometrico,
			String pagoBancoDiners, String numeroCuenta, String codigoConcepto, String descripcionConcepto,
			String detalleClienteFondos, String totalAPagar, String tipoCuenta, String nombreCliente,
			String codigoBanco, String pi, String montoTotalDebitarNoti, String codAplicacion,
			List<ListaDiferidoAbonoRequest> listaDiferidosPrecancelar) {
		super();
		this.entidad = entidad;
		this.marca = marca;
		this.tipoTarjeta = tipoTarjeta;
		this.numeroTarjeta = numeroTarjeta;
		this.numeroIdentificacion = numeroIdentificacion;
		this.tipoIdentificacion = tipoIdentificacion;
		this.usuarioGenerico = usuarioGenerico;
		this.usuarioBiometrico = usuarioBiometrico;
		this.pagoBancoDiners = pagoBancoDiners;
		this.numeroCuenta = numeroCuenta;
		this.codigoConcepto = codigoConcepto;
		this.descripcionConcepto = descripcionConcepto;
		this.detalleClienteFondos = detalleClienteFondos;
		this.totalAPagar = totalAPagar;
		this.tipoCuenta = tipoCuenta;
		this.nombreCliente = nombreCliente;
		this.codigoBanco = codigoBanco;
		this.pi = pi;
		this.montoTotalDebitarNoti = montoTotalDebitarNoti;
		this.codAplicacion = codAplicacion;
		this.listaDiferidosPrecancelar = listaDiferidosPrecancelar;
	}
	
	/**
	 * @return the entidad
	 */
	public String getEntidad() {
		return entidad;
	}
	
	/**
	 * @param entidad the entidad to set
	 */
	public void setEntidad(String entidad) {
		this.entidad = entidad;
	}
	
	/**
	 * @return the marca
	 */
	public String getMarca() {
		return marca;
	}
	
	/**
	 * @param marca the marca to set
	 */
	public void setMarca(String marca) {
		this.marca = marca;
	}
	
	/**
	 * @return the tipoTarjeta
	 */
	public String getTipoTarjeta() {
		return tipoTarjeta;
	}
	
	/**
	 * @param tipoTarjeta the tipoTarjeta to set
	 */
	public void setTipoTarjeta(String tipoTarjeta) {
		this.tipoTarjeta = tipoTarjeta;
	}
	
	/**
	 * @return the numeroTarjeta
	 */
	public String getNumeroTarjeta() {
		return numeroTarjeta;
	}
	
	/**
	 * @param numeroTarjeta the numeroTarjeta to set
	 */
	public void setNumeroTarjeta(String numeroTarjeta) {
		this.numeroTarjeta = numeroTarjeta;
	}
	
	/**
	 * @return the numeroIdentificacion
	 */
	public String getNumeroIdentificacion() {
		return numeroIdentificacion;
	}
	
	/**
	 * @param numeroIdentificacion the numeroIdentificacion to set
	 */
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}
	
	/**
	 * @return the tipoIdentificacion
	 */
	public String getTipoIdentificacion() {
		return tipoIdentificacion;
	}
	
	/**
	 * @param tipoIdentificacion the tipoIdentificacion to set
	 */
	public void setTipoIdentificacion(String tipoIdentificacion) {
		this.tipoIdentificacion = tipoIdentificacion;
	}
	
	/**
	 * @return the usuarioGenerico
	 */
	public String getUsuarioGenerico() {
		return usuarioGenerico;
	}
	
	/**
	 * @param usuarioGenerico the usuarioGenerico to set
	 */
	public void setUsuarioGenerico(String usuarioGenerico) {
		this.usuarioGenerico = usuarioGenerico;
	}
	
	/**
	 * @return the usuarioBiometrico
	 */
	public String getUsuarioBiometrico() {
		return usuarioBiometrico;
	}
	
	/**
	 * @param usuarioBiometrico the usuarioBiometrico to set
	 */
	public void setUsuarioBiometrico(String usuarioBiometrico) {
		this.usuarioBiometrico = usuarioBiometrico;
	}
	
	/**
	 * @return the pagoBancoDiners
	 */
	public String getPagoBancoDiners() {
		return pagoBancoDiners;
	}
	
	/**
	 * @param pagoBancoDiners the pagoBancoDiners to set
	 */
	public void setPagoBancoDiners(String pagoBancoDiners) {
		this.pagoBancoDiners = pagoBancoDiners;
	}
	
	/**
	 * @return the numeroCuenta
	 */
	public String getNumeroCuenta() {
		return numeroCuenta;
	}
	
	/**
	 * @param numeroCuenta the numeroCuenta to set
	 */
	public void setNumeroCuenta(String numeroCuenta) {
		this.numeroCuenta = numeroCuenta;
	}
	
	/**
	 * @return the codigoConcepto
	 */
	public String getCodigoConcepto() {
		return codigoConcepto;
	}
	
	/**
	 * @param codigoConcepto the codigoConcepto to set
	 */
	public void setCodigoConcepto(String codigoConcepto) {
		this.codigoConcepto = codigoConcepto;
	}
	
	/**
	 * @return the descripcionConcepto
	 */
	public String getDescripcionConcepto() {
		return descripcionConcepto;
	}
	
	/**
	 * @param descripcionConcepto the descripcionConcepto to set
	 */
	public void setDescripcionConcepto(String descripcionConcepto) {
		this.descripcionConcepto = descripcionConcepto;
	}
	
	/**
	 * @return the detalleClienteFondos
	 */
	public String getDetalleClienteFondos() {
		return detalleClienteFondos;
	}
	
	/**
	 * @param detalleClienteFondos the detalleClienteFondos to set
	 */
	public void setDetalleClienteFondos(String detalleClienteFondos) {
		this.detalleClienteFondos = detalleClienteFondos;
	}
	
	/**
	 * @return the totalAPagar
	 */
	public String getTotalAPagar() {
		return totalAPagar;
	}
	
	/**
	 * @param totalAPagar the totalAPagar to set
	 */
	public void setTotalAPagar(String totalAPagar) {
		this.totalAPagar = totalAPagar;
	}
	
	/**
	 * @return the tipoCuenta
	 */
	public String getTipoCuenta() {
		return tipoCuenta;
	}
	
	/**
	 * @param tipoCuenta the tipoCuenta to set
	 */
	public void setTipoCuenta(String tipoCuenta) {
		this.tipoCuenta = tipoCuenta;
	}
	
	/**
	 * @return the nombreCliente
	 */
	public String getNombreCliente() {
		return nombreCliente;
	}
	
	/**
	 * @param nombreCliente the nombreCliente to set
	 */
	public void setNombreCliente(String nombreCliente) {
		this.nombreCliente = nombreCliente;
	}
	
	/**
	 * @return the codigoBanco
	 */
	public String getCodigoBanco() {
		return codigoBanco;
	}
	
	/**
	 * @param codigoBanco the codigoBanco to set
	 */
	public void setCodigoBanco(String codigoBanco) {
		this.codigoBanco = codigoBanco;
	}
	
	/**
	 * @return the pi
	 */
	public String getPi() {
		return pi;
	}
	
	/**
	 * @param pi the pi to set
	 */
	public void setPi(String pi) {
		this.pi = pi;
	}
	
	/**
	 * @return the montoTotalDebitarNoti
	 */
	public String getMontoTotalDebitarNoti() {
		return montoTotalDebitarNoti;
	}
	
	/**
	 * @param montoTotalDebitarNoti the montoTotalDebitarNoti to set
	 */
	public void setMontoTotalDebitarNoti(String montoTotalDebitarNoti) {
		this.montoTotalDebitarNoti = montoTotalDebitarNoti;
	}
	
	/**
	 * @return the codAplicacion
	 */
	public String getCodAplicacion() {
		return codAplicacion;
	}
	
	/**
	 * @param codAplicacion the codAplicacion to set
	 */
	public void setCodAplicacion(String codAplicacion) {
		this.codAplicacion = codAplicacion;
	}
	
	/**
	 * @return the listaDiferidosPrecancelar
	 */
	public List<ListaDiferidoAbonoRequest> getListaDiferidosPrecancelar() {
		return listaDiferidosPrecancelar;
	}
	
	/**
	 * @param listaDiferidosPrecancelar the listaDiferidosPrecancelar to set
	 */
	public void setListaDiferidosPrecancelar(List<ListaDiferidoAbonoRequest> listaDiferidosPrecancelar) {
		this.listaDiferidosPrecancelar = listaDiferidosPrecancelar;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/notificar/model/ListaDiferidoAbonoRequest.java`

**Size**: 7,695 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.notificar.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ListaDiferidoAbonoRequest implements Serializable {
	
	
	/**
	 * 
	 */
	private static final long serialVersionUID = -2522142439217633664L;
	
	private String numeroTarjetaDiferido;
	private String numeroTarjetaEnmascarada;
	private String codigoEstablecimiento;
	private String nombreEstablecimiento;
	private String numeroBoleta;
	private String numeroRecap;
	private String numeroVale;
	private String fechaVale;
	private String codigoAjuste;
	private String montoPrecancelar;
	private String valorTotalDiferido;
	private String saldoPendienteFecha;
	private String valorCuota;
	private String numeroCuotaPendiente;
	private String numeroTotalCuota;
	private String codigoMoneda;
	private String tipoDiferido;
	private String codigoUnico;
	private String saldoPendiente;
	
	 
	//Constructor_Vacio
	public ListaDiferidoAbonoRequest() {
		super();
	}
	
	//Constructor_Campos
	public ListaDiferidoAbonoRequest(String numeroTarjetaDiferido, String numeroTarjetaEnmascarada, String codigoEstablecimiento,
			String nombreEstablecimiento, String numeroBoleta, String numeroRecap, String numeroVale, String fechaVale,
			String codigoAjuste, String montoPrecancelar, String valorTotalDiferido, String saldoPendienteFecha,
			String valorCuota, String numeroCuotaPendiente, String numeroTotalCuota, String codigoMoneda,
			String tipoDiferido, String codigoUnico, String saldoPendiente) {
		super();
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
		this.numeroTarjetaEnmascarada = numeroTarjetaEnmascarada;
		this.codigoEstablecimiento = codigoEstablecimiento;
		this.nombreEstablecimiento = nombreEstablecimiento;
		this.numeroBoleta = numeroBoleta;
		this.numeroRecap = numeroRecap;
		this.numeroVale = numeroVale;
		this.fechaVale = fechaVale;
		this.codigoAjuste = codigoAjuste;
		this.montoPrecancelar = montoPrecancelar;
		this.valorTotalDiferido = valorTotalDiferido;
		this.saldoPendienteFecha = saldoPendienteFecha;
		this.valorCuota = valorCuota;
		this.numeroCuotaPendiente = numeroCuotaPendiente;
		this.numeroTotalCuota = numeroTotalCuota;
		this.codigoMoneda = codigoMoneda;
		this.tipoDiferido = tipoDiferido;
		this.codigoUnico = codigoUnico;
		this.saldoPendiente = saldoPendiente;
	}
	
	/**
	 * @return the numeroTarjetaDiferido
	 */
	public String getNumeroTarjetaDiferido() {
		return numeroTarjetaDiferido;
	}

	/**
	 * @param numeroTarjetaDiferido the numeroTarjetaDiferido to set
	 */
	public void setNumeroTarjetaDiferido(String numeroTarjetaDiferido) {
		this.numeroTarjetaDiferido = numeroTarjetaDiferido;
	}
	/**
	 * @return the numeroTarjetaEnmascarada
	 */
	public String getNumeroTarjetaEnmascarada() {
		return numeroTarjetaEnmascarada;
	}

	/**
	 * @param numeroTarjetaEnmascarada the numeroTarjetaEnmascarada to set
	 */
	public void setNumeroTarjetaEnmascarada(String numeroTarjetaEnmascarada) {
		this.numeroTarjetaEnmascarada = numeroTarjetaEnmascarada;
	}

	/**
	 * @return the codigoEstablecimiento
	 */
	public String getCodigoEstablecimiento() {
		return codigoEstablecimiento;
	}
	/**
	 * @param codigoEstablecimiento the codigoEstablecimiento to set
	 */
	public void setCodigoEstablecimiento(String codigoEstablecimiento) {
		this.codigoEstablecimiento = codigoEstablecimiento;
	}
	
	/**
	 * @return the nombreEstablecimiento
	 */
	public String getNombreEstablecimiento() {
		return nombreEstablecimiento;
	}

	/**
	 * @param nombreEstablecimiento the nombreEstablecimiento to set
	 */
	public void setNombreEstablecimiento(String nombreEstablecimiento) {
		this.nombreEstablecimiento = nombreEstablecimiento;
	}
	
	/**
	 * @return the numeroBoleta
	 */
	public String getNumeroBoleta() {
		return numeroBoleta;
	}
	/**
	 * @param numeroBoleta the numeroBoleta to set
	 */
	public void setNumeroBoleta(String numeroBoleta) {
		this.numeroBoleta = numeroBoleta;
	}
	/**
	 * @return the numeroRecap
	 */
	public String getNumeroRecap() {
		return numeroRecap;
	}
	/**
	 * @param numeroRecap the numeroRecap to set
	 */
	public void setNumeroRecap(String numeroRecap) {
		this.numeroRecap = numeroRecap;
	}
	/**
	 * @return the numeroVale
	 */
	public String getNumeroVale() {
		return numeroVale;
	}
	/**
	 * @param numeroVale the numeroVale to set
	 */
	public void setNumeroVale(String numeroVale) {
		this.numeroVale = numeroVale;
	}
	/**
	 * @return the fechaVale
	 */
	public String getFechaVale() {
		return fechaVale;
	}
	/**
	 * @param fechaVale the fechaVale to set
	 */
	public void setFechaVale(String fechaVale) {
		this.fechaVale = fechaVale;
	}
	/**
	 * @return the codigoAjuste
	 */
	public String getCodigoAjuste() {
		return codigoAjuste;
	}
	/**
	 * @param codigoAjuste the codigoAjuste to set
	 */
	public void setCodigoAjuste(String codigoAjuste) {
		this.codigoAjuste = codigoAjuste;
	}
	/**
	 * @return the montoPrecancelar
	 */
	public String getMontoPrecancelar() {
		return montoPrecancelar;
	}
	/**
	 * @param montoPrecancelar the montoPrecancelar to set
	 */
	public void setMontoPrecancelar(String montoPrecancelar) {
		this.montoPrecancelar = montoPrecancelar;
	}
	/**
	 * @return the valorTotalDiferido
	 */
	public String getValorTotalDiferido() {
		return valorTotalDiferido;
	}
	/**
	 * @param valorTotalDiferido the valorTotalDiferido to set
	 */
	public void setValorTotalDiferido(String valorTotalDiferido) {
		this.valorTotalDiferido = valorTotalDiferido;
	}
	/**
	 * @return the saldoPendienteFecha
	 */
	public String getSaldoPendienteFecha() {
		return saldoPendienteFecha;
	}
	/**
	 * @param saldoPendienteFecha the saldoPendienteFecha to set
	 */
	public void setSaldoPendienteFecha(String saldoPendienteFecha) {
		this.saldoPendienteFecha = saldoPendienteFecha;
	}
	/**
	 * @return the valorCuota
	 */
	public String getValorCuota() {
		return valorCuota;
	}
	/**
	 * @param valorCuota the valorCuota to set
	 */
	public void setValorCuota(String valorCuota) {
		this.valorCuota = valorCuota;
	}
	/**
	 * @return the numeroCuotaPendiente
	 */
	public String getNumeroCuotaPendiente() {
		return numeroCuotaPendiente;
	}
	/**
	 * @param numeroCuotaPendiente the numeroCuotaPendiente to set
	 */
	public void setNumeroCuotaPendiente(String numeroCuotaPendiente) {
		this.numeroCuotaPendiente = numeroCuotaPendiente;
	}
	/**
	 * @return the numeroTotalCuota
	 */
	public String getNumeroTotalCuota() {
		return numeroTotalCuota;
	}
	/**
	 * @param numeroTotalCuota the numeroTotalCuota to set
	 */
	public void setNumeroTotalCuota(String numeroTotalCuota) {
		this.numeroTotalCuota = numeroTotalCuota;
	}
	/**
	 * @return the codigoMoneda
	 */
	public String getCodigoMoneda() {
		return codigoMoneda;
	}
	/**
	 * @param codigoMoneda the codigoMoneda to set
	 */
	public void setCodigoMoneda(String codigoMoneda) {
		this.codigoMoneda = codigoMoneda;
	}
	/**
	 * @return the tipoDiferido
	 */
	public String getTipoDiferido() {
		return tipoDiferido;
	}
	/**
	 * @param tipoDiferido the tipoDiferido to set
	 */
	public void setTipoDiferido(String tipoDiferido) {
		this.tipoDiferido = tipoDiferido;
	}
	/**
	 * @return the codigoUnico
	 */
	public String getCodigoUnico() {
		return codigoUnico;
	}
	/**
	 * @param codigoUnico the codigoUnico to set
	 */
	public void setCodigoUnico(String codigoUnico) {
		this.codigoUnico = codigoUnico;
	}
	/**
	 * @return the saldoPendiente
	 */
	public String getSaldoPendiente() {
		return saldoPendiente;
	}
	/**
	 * @param saldoPendiente the saldoPendiente to set
	 */
	public void setSaldoPendiente(String saldoPendiente) {
		this.saldoPendiente = saldoPendiente;
	}	

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/propiedades/Bcnams062Properties.java`

**Size**: 4,782 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.propiedades;

import javax.inject.Inject;
import javax.inject.Singleton;

import org.eclipse.microprofile.config.inject.ConfigProperty;

@Singleton
public class Bcnams062Properties {

	@Inject
	@ConfigProperty(name = "as400.bcnams062.hostname")
	String hostname;

	@Inject
	@ConfigProperty(name = "as400.bcnams062.moduloRPG")
	String moduloRPG;
	
	@Inject
	@ConfigProperty(name = "as400.bcnams062.programa.consultar")
	String programaConsultarAbono;
	
	@Inject
	@ConfigProperty(name = "as400.bcnams062.programa.grabar")
	String programaGrabarAbono;
	
	@Inject
	@ConfigProperty(name = "as400.bcnams062.libraryList")
	String libraryList;
	
	@Inject
	@ConfigProperty(name = "as400.bcnams062.rutaPath")
	String rutaPath;
	
	@Inject
	@ConfigProperty(name = "as400.bcnams062.comandoRPG")
	String comandoRPG;
	
	@Inject
	@ConfigProperty(name = "as400.bcnams062.longitudSalida.consultar")
	String longitudSalidaConsultarAbono;
	
	@Inject
	@ConfigProperty(name = "as400.bcnams062.longitudSalida.grabar")
	String longitudSalidaGrabarAbono;
		
	@Inject
	@ConfigProperty(name = "as400.bcnams062.limpiarCache")
	String limpiarCache;

	//Constructor_Vacio
	public Bcnams062Properties() {
		super();
	}

	//Constructor_Campos
	public Bcnams062Properties(String hostname, String moduloRPG, String programaConsultarAbono,
			String programaGrabarAbono, String libraryList, String rutaPath,
			String comandoRPG, String longitudSalidaConsultarAbono, String longitudSalidaGrabarAbono,
			String limpiarCache) {
		super();
		this.hostname = hostname;
		this.moduloRPG = moduloRPG;
		this.programaConsultarAbono = programaConsultarAbono;
		this.programaGrabarAbono = programaGrabarAbono;
		this.libraryList = libraryList;
		this.rutaPath = rutaPath;
		this.comandoRPG = comandoRPG;
		this.longitudSalidaConsultarAbono = longitudSalidaConsultarAbono;
		this.longitudSalidaGrabarAbono = longitudSalidaGrabarAbono;
		this.limpiarCache = limpiarCache;
	}

	/**
	 * @return the hostname
	 */
	public String getHostname() {
		return hostname;
	}

	/**
	 * @param hostname the hostname to set
	 */
	public void setHostname(String hostname) {
		this.hostname = hostname;
	}

	/**
	 * @return the moduloRPG
	 */
	public String getModuloRPG() {
		return moduloRPG;
	}

	/**
	 * @param moduloRPG the moduloRPG to set
	 */
	public void setModuloRPG(String moduloRPG) {
		this.moduloRPG = moduloRPG;
	}

	/**
	 * @return the programaConsultarAbono
	 */
	public String getProgramaConsultarAbono() {
		return programaConsultarAbono;
	}

	/**
	 * @param programaConsultarAbono the programaConsultarAbono to set
	 */
	public void setProgramaConsultarAbono(String programaConsultarAbono) {
		this.programaConsultarAbono = programaConsultarAbono;
	}

	/**
	 * @return the programaGrabarAbono
	 */
	public String getProgramaGrabarAbono() {
		return programaGrabarAbono;
	}

	/**
	 * @param programaGrabarAbono the programaGrabarAbono to set
	 */
	public void setProgramaGrabarAbono(String programaGrabarAbono) {
		this.programaGrabarAbono = programaGrabarAbono;
	}

	/**
	 * @return the libraryList
	 */
	public String getLibraryList() {
		return libraryList;
	}

	/**
	 * @param libraryList the libraryList to set
	 */
	public void setLibraryList(String libraryList) {
		this.libraryList = libraryList;
	}

	/**
	 * @return the rutaPath
	 */
	public String getRutaPath() {
		return rutaPath;
	}

	/**
	 * @param rutaPath the rutaPath to set
	 */
	public void setRutaPath(String rutaPath) {
		this.rutaPath = rutaPath;
	}

	/**
	 * @return the comandoRPG
	 */
	public String getComandoRPG() {
		return comandoRPG;
	}

	/**
	 * @param comandoRPG the comandoRPG to set
	 */
	public void setComandoRPG(String comandoRPG) {
		this.comandoRPG = comandoRPG;
	}

	/**
	 * @return the longitudSalidaConsultarAbono
	 */
	public String getLongitudSalidaConsultarAbono() {
		return longitudSalidaConsultarAbono;
	}

	/**
	 * @param longitudSalidaConsultarAbono the longitudSalidaConsultarAbono to set
	 */
	public void setLongitudSalidaConsultarAbono(String longitudSalidaConsultarAbono) {
		this.longitudSalidaConsultarAbono = longitudSalidaConsultarAbono;
	}

	/**
	 * @return the longitudSalidaGrabarAbono
	 */
	public String getLongitudSalidaGrabarAbono() {
		return longitudSalidaGrabarAbono;
	}

	/**
	 * @param longitudSalidaGrabarAbono the longitudSalidaGrabarAbono to set
	 */
	public void setLongitudSalidaGrabarAbono(String longitudSalidaGrabarAbono) {
		this.longitudSalidaGrabarAbono = longitudSalidaGrabarAbono;
	}

	/**
	 * @return the limpiarCache
	 */
	public String getLimpiarCache() {
		return limpiarCache;
	}

	/**
	 * @param limpiarCache the limpiarCache to set
	 */
	public void setLimpiarCache(String limpiarCache) {
		this.limpiarCache = limpiarCache;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/propiedades/ConfiguracionProperties.java`

**Size**: 1,750 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.propiedades;

import javax.inject.Singleton;

import org.eclipse.microprofile.config.inject.ConfigProperty;

@Singleton
public class ConfiguracionProperties {

	@ConfigProperty(name = "llaves.criptograficas.canal.url")
	private String rutaLlavesCanal;

	@ConfigProperty(name = "llaves.criptograficas.aplicacion.canal.url")
	private String rutaLlavesAplicacionCanal;

	@ConfigProperty(name = "llaves.simetrica.tamanio")
	private int tamanioLlave;

	//Constructor_Vacio
	public ConfiguracionProperties() {
		super();
	}

	//Constructor_Campos
	public ConfiguracionProperties(String rutaLlavesCanal, String rutaLlavesAplicacionCanal, int tamanioLlave) {
		super();
		this.rutaLlavesCanal = rutaLlavesCanal;
		this.rutaLlavesAplicacionCanal = rutaLlavesAplicacionCanal;
		this.tamanioLlave = tamanioLlave;
	}

	/**
	 * @return the rutaLlavesCanal
	 */
	public String getRutaLlavesCanal() {
		return rutaLlavesCanal;
	}

	/**
	 * @param rutaLlavesCanal the rutaLlavesCanal to set
	 */
	public void setRutaLlavesCanal(String rutaLlavesCanal) {
		this.rutaLlavesCanal = rutaLlavesCanal;
	}

	/**
	 * @return the rutaLlavesAplicacionCanal
	 */
	public String getRutaLlavesAplicacionCanal() {
		return rutaLlavesAplicacionCanal;
	}

	/**
	 * @param rutaLlavesAplicacionCanal the rutaLlavesAplicacionCanal to set
	 */
	public void setRutaLlavesAplicacionCanal(String rutaLlavesAplicacionCanal) {
		this.rutaLlavesAplicacionCanal = rutaLlavesAplicacionCanal;
	}

	/**
	 * @return the tamanioLlave
	 */
	public int getTamanioLlave() {
		return tamanioLlave;
	}

	/**
	 * @param tamanioLlave the tamanioLlave to set
	 */
	public void setTamanioLlave(int tamanioLlave) {
		this.tamanioLlave = tamanioLlave;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/providers/AS400CaoProviderMapper.java`

**Size**: 2,012 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.providers;

import java.io.ByteArrayInputStream;

import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.ext.ResponseExceptionMapper;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;

import ec.com.dinersclub.dto.IDinError;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;

public class AS400CaoProviderMapper implements ResponseExceptionMapper<RuntimeException> {

	private ObjectMapper mapper;

	public AS400CaoProviderMapper() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	@Override
	public RuntimeException toThrowable(Response response) {

		int status = response.getStatus();
		String reason = response.getStatusInfo().getReasonPhrase();

		String msgJson = getBody(response);

		switch (status) {

		case 400:
			return new MicroservicioError(this.obtenerDinError(msgJson));

		case 500:
			return new MicroservicioExcepcion(this.obtenerDinError(msgJson));

		default:
			return new MicroservicioExcepcion(null, "Conector AS400 CAO", reason, reason);
		}
	}

	private static String getBody(Response response) {

		if (response.getEntity() instanceof ByteArrayInputStream) {
			ByteArrayInputStream is = (ByteArrayInputStream) response.getEntity();
			byte[] bytes = new byte[is.available()];
			is.read(bytes, 0, is.available());
			return new String(bytes);
		}

		return null;
	}

	private IDinError obtenerDinError(String msgJson) {

		try {

			return mapper.readValue(msgJson, new TypeReference<ResponseAS400<Object>>() {
			}).getDinError();

		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e,"Obtener DinError AS400 CAO");
		}

	}
}
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/providers/AS400GestorProviderMapper.java`

**Size**: 2,024 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.providers;

import java.io.ByteArrayInputStream;

import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.ext.ResponseExceptionMapper;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;

import ec.com.dinersclub.dto.IDinError;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;

public class AS400GestorProviderMapper implements ResponseExceptionMapper<RuntimeException> {

	private ObjectMapper mapper;

	public AS400GestorProviderMapper() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	@Override
	public RuntimeException toThrowable(Response response) {

		int status = response.getStatus();
		String reason = response.getStatusInfo().getReasonPhrase();

		String msgJson = getBody(response);

		switch (status) {

		case 400:
			return new MicroservicioError(this.obtenerDinError(msgJson));

		case 500:
			return new MicroservicioExcepcion(this.obtenerDinError(msgJson));

		default:
			return new MicroservicioExcepcion(null, "Conector AS400 GESTOR", reason, reason);
		}
	}

	private static String getBody(Response response) {

		if (response.getEntity() instanceof ByteArrayInputStream) {
			ByteArrayInputStream is = (ByteArrayInputStream) response.getEntity();
			byte[] bytes = new byte[is.available()];
			is.read(bytes, 0, is.available());
			return new String(bytes);
		}

		return null;
	}

	private IDinError obtenerDinError(String msgJson) {

		try {

			return mapper.readValue(msgJson, new TypeReference<ResponseAS400<Object>>() {
			}).getDinError();

		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e,"Obtener DinError AS400 GESTOR");
		}

	}
}
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/providers/ConectorT24ProviderMapper.java`

**Size**: 3,101 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.providers;

import java.io.ByteArrayInputStream;

import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.ext.ResponseExceptionMapper;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;

import ec.com.dinersclub.dto.BodyRs;
import ec.com.dinersclub.dto.ErrorRs;
import ec.com.dinersclub.dto.IDinError;
import ec.com.dinersclub.dto.ResponseRs;
import ec.com.dinersclub.dto.t24.ErrorDetail;
import ec.com.dinersclub.dto.t24.ErrorT24;
import ec.com.dinersclub.dto.t24.ResponseErrorT24;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;

public class ConectorT24ProviderMapper implements ResponseExceptionMapper<RuntimeException> {

	private ObjectMapper mapper;
	private static final String ORIGEN = "T24";
	private static final String NEGOCIO = "N";
	private static final String TECNICO = "T";
	private static final String CODIGO_DEFAULT_PROVEEDOR = "8888";

	public ConectorT24ProviderMapper() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	@Override
	public RuntimeException toThrowable(Response response) {

		int status = response.getStatus();
		String reason = response.getStatusInfo().getReasonPhrase();

		String msgJson = getBody(response);

		switch (status) {
		case 400:
			return new MicroservicioError(this.obtenerDinError(msgJson, NEGOCIO));

		case 500:
			return new MicroservicioExcepcion(this.obtenerDinError(msgJson, TECNICO));

		default:
			return new MicroservicioExcepcion("", "Conector T24", reason, reason);
		}
	}

	private IDinError obtenerDinError(String msgJson, String tipo) {

		try {

			ResponseRs<BodyRs<ResponseErrorT24>> responseRs = mapper.readValue(msgJson,
					new TypeReference<ResponseRs<BodyRs<ResponseErrorT24>>>() {
					});
			if (responseRs.getDinError().getCodigo().equals(CODIGO_DEFAULT_PROVEEDOR)) {

				ResponseErrorT24 responseErrorT24 = responseRs.getDinBody().getContent();
				ErrorT24 errort24 = responseErrorT24.getError();

				if (errort24.getCode() != null) {
					return new ErrorRs(tipo, errort24.getCode(), ORIGEN, errort24.getMessage(), errort24.getType());
				}

				if (errort24.getErrorDetails() != null && !errort24.getErrorDetails().isEmpty()) {
					ErrorDetail errorDetail = errort24.getErrorDetails().get(0);
					return new ErrorRs(tipo, errorDetail.getCode(), ORIGEN, errorDetail.getMessage(),
							errorDetail.getFieldName());
				}
			}
			return responseRs.getDinError();

		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e, "Obtener DinError Conector T24");
		}
	}

	private static String getBody(Response response) {
		ByteArrayInputStream is = (ByteArrayInputStream) response.getEntity();
		byte[] bytes = new byte[is.available()];
		is.read(bytes, 0, is.available());
		return new String(bytes);
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/proxy/As400Cao.java`

**Size**: 713 characters

```java
/**
 * 
 */
package ec.com.dinersclub.dddmodules.infrastructure.proxy;

import javax.annotation.security.PermitAll;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.annotation.RegisterProvider;
import org.eclipse.microprofile.rest.client.inject.RegisterRestClient;

import ec.com.dinersclub.dddmodules.infrastructure.providers.AS400CaoProviderMapper;

/**
 * @author Diners
 *
 */
@Path("/v2")
@RegisterProvider(value = AS400CaoProviderMapper.class , priority = 50)
@RegisterRestClient(configKey = "conectorAs400-gestor")
public interface As400Cao {
	
	@POST
	@PermitAll
	@Path("/AS400/ejecutar")
	Response ejecutar(String json);

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/proxy/As400Gestor.java`

**Size**: 722 characters

```java
/**
 * 
 */
package ec.com.dinersclub.dddmodules.infrastructure.proxy;

import javax.annotation.security.PermitAll;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.annotation.RegisterProvider;
import org.eclipse.microprofile.rest.client.inject.RegisterRestClient;

import ec.com.dinersclub.dddmodules.infrastructure.providers.AS400GestorProviderMapper;

/**
 * @author Diners
 *
 */
@Path("/v2")
@RegisterProvider(value = AS400GestorProviderMapper.class , priority = 50)
@RegisterRestClient(configKey = "conectorAs400-gestor")
public interface As400Gestor {
	
	@POST
	@PermitAll
	@Path("/AS400/ejecutar")
	Response ejecutar(String json);

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/repository/CalcularAbonoRepository.java`

**Size**: 18,864 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.repository;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.stream.Collectors;
import java.util.stream.IntStream;
import java.util.stream.Stream;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.inject.RestClient;
import org.jboss.logging.Logger;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import ec.com.dinersclub.dddmodules.domain.calcular.model.DiferidoAbonoCalcularResponse;
import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyRequestCalcularAbono;
import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyResponseCalcularAbono;
import ec.com.dinersclub.dddmodules.infrastructure.calcular.model.Bcnams062CalcularEntrada;
import ec.com.dinersclub.dddmodules.infrastructure.calcular.model.DiferidosAbonoCalcularEntrada;
import ec.com.dinersclub.dddmodules.infrastructure.calcular.model.DinBodyRequestCalcularBcnams062;
import ec.com.dinersclub.dddmodules.infrastructure.calcular.model.DinBodyResponseCalcularBcnams062;
import ec.com.dinersclub.dddmodules.infrastructure.criptografia.CifradoEntrada;
import ec.com.dinersclub.dddmodules.infrastructure.criptografia.CifradoRespuesta;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.UtilitariosExt;
import ec.com.dinersclub.dddmodules.infrastructure.propiedades.Bcnams062Properties;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.As400Gestor;
import ec.com.dinersclub.dto.ErrorMs;
import ec.com.dinersclub.dto.FactoryAS400;
import ec.com.dinersclub.dto.HeaderAS400;
import ec.com.dinersclub.dto.RequestAS400;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

@ApplicationScoped
public class CalcularAbonoRepository {
	
	@Inject
	@RestClient
	As400Gestor conectorAs400;

	@Inject
	Bcnams062Properties bcnams062Properties;

	@Inject
	CifradoEntrada cifradoEntrada;
	
	@Inject
	CifradoRespuesta cifradoRespuesta;

	ObjectMapper mapper;

	// Declaracion_Constantes
	private static final String CODIGO_AS400_DEFAULT = "9999";
	private static final String MENSAJE_AS400_DEFAULT = "Error Interno del servicio AS400";
	private static final Integer INDEXINICIO = 0;
	private static final Integer INDEXFIN = 20;
	private static final String TIPO_RESPUESTA_EXITOSA = "N";
	private static final String ORIGEN_RESPUESTA_EXITOSA = "MS";
	private static final String CODIGO_RESPUESTA_EXITOSA = "0000";
	private static final String MENSAJE_RESPUESTA_EXITOSA = "Consulta Exitosa";
	private static final String DETALLE_RESPUESTA_EXITOSA = "OK";
	
	private static final Logger LOGGER = Logger.getLogger(CalcularAbonoRepository.class);

	public CalcularAbonoRepository() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	public ResponseMs<DinBodyResponseCalcularAbono> calcularAbono(RequestMs<DinBodyRequestCalcularAbono> entrada)
			throws AbstractMsExcepcion {

		String tarjetaEnClaro = "";
		ResponseAS400<DinBodyResponseCalcularBcnams062> responseBcnams062;

		HeaderAS400 header = new FactoryAS400().mapearDinHeader(entrada.getDinHeader());
		header.setComandoRPG(bcnams062Properties.getComandoRPG());
		header.setHostname(bcnams062Properties.getHostname());
		header.setLibraryList(bcnams062Properties.getLibraryList());
		header.setLimpiarCache(bcnams062Properties.getLimpiarCache());
		header.setModuloRPG(bcnams062Properties.getModuloRPG());
		header.setPrograma(bcnams062Properties.getProgramaGrabarAbono());
		header.setRutaPath(bcnams062Properties.getRutaPath());

		DinBodyRequestCalcularBcnams062 dinBody = new DinBodyRequestCalcularBcnams062();
		Bcnams062CalcularEntrada bcnams062Entrada = new Bcnams062CalcularEntrada();

		// Seteo_Entidad
		if (entrada.getDinBody().getEntidad() != null || entrada.getDinBody().getEntidad() != "") {

			bcnams062Entrada.setEntidad(entrada.getDinBody().getEntidad().trim());
		}

		// Seteo_Marca
		if (entrada.getDinBody().getMarca() != null || entrada.getDinBody().getMarca() != "") {

			bcnams062Entrada.setMarca(entrada.getDinBody().getMarca().trim());
		}
		
		// Seteo_Tipo_Tarjeta
		if (entrada.getDinBody().getTipoTarjeta() != null || entrada.getDinBody().getTipoTarjeta() != "") {

			bcnams062Entrada.setTipoTarjeta(entrada.getDinBody().getTipoTarjeta().trim());
		}
		
		// Seteo_Numero_Tarjeta_en_Claro
		if (entrada.getDinBody().getNumeroTarjeta() != null || entrada.getDinBody().getNumeroTarjeta() != "") {

			tarjetaEnClaro = desencriptarTarjeta(entrada, entrada.getDinBody().getNumeroTarjeta());
			bcnams062Entrada.setNumeroTarjeta(new BigDecimal(tarjetaEnClaro));
		}

		// Seteo_Tipo_Numero_Identidficacion
		if (entrada.getDinBody().getNumeroIdentificacion() != null || entrada.getDinBody().getNumeroIdentificacion() != "") {

			bcnams062Entrada.setNumeroIdentificacion(entrada.getDinBody().getNumeroIdentificacion().trim());
		}
		
		// Seteo_Usuario_Generico
		if (entrada.getDinBody().getUsuarioGenerico() != null || entrada.getDinBody().getUsuarioGenerico() != "") {

			if(entrada.getDinBody().getUsuarioGenerico().length() > 10) {
				bcnams062Entrada.setUsuarioGenerico(entrada.getDinBody().getUsuarioGenerico().trim().substring(0, 10));
			}else {
				bcnams062Entrada.setUsuarioGenerico(entrada.getDinBody().getUsuarioGenerico().trim());
			}
		}
		
		// Seteo_Usuario_Biometrico
		if (entrada.getDinBody().getUsuarioBiometrico() != null || entrada.getDinBody().getUsuarioBiometrico() != "") {

			if(entrada.getDinBody().getUsuarioBiometrico().length() > 16) {
				
				bcnams062Entrada.setUsuarioBiometrico(entrada.getDinBody().getUsuarioBiometrico().trim().substring(0, 16));
				
			}else {
				
				bcnams062Entrada.setUsuarioBiometrico(entrada.getDinBody().getUsuarioBiometrico().trim());
			}
		}
		
		// Seteo_Lista_Consumos_Diferidos_Abonar
		if (Objects.isNull(entrada.getDinBody().getListaDiferidosCalcularAbonos())) {

			bcnams062Entrada.setListaDiferidosCalcularAbonos(armarListaVaciaDiferidosAbonoCalcular(INDEXINICIO, INDEXFIN));

		} else {

			bcnams062Entrada.setListaDiferidosCalcularAbonos(armarListaDiferidosAbonoCalcular(entrada));
		}
		
		dinBody.setBcnams062CalcularEntrada(bcnams062Entrada);
		RequestAS400<DinBodyRequestCalcularBcnams062> requestAS400 = new RequestAS400<>(header, dinBody);

		Response respuestaAS400 = conectorAs400.ejecutar(UtilitariosExt.convertirObjetToString(requestAS400));

		responseBcnams062 = procesarRespuestaAS400(respuestaAS400.readEntity(ObjectNode.class));

		return this.asignarDatosResponse(responseBcnams062, entrada);
	}

	//procesarRespuestaAS400
	private ResponseAS400<DinBodyResponseCalcularBcnams062> procesarRespuestaAS400(ObjectNode respuetasAS400)
			throws AbstractMsExcepcion {
		try {
			return mapper.readValue(respuetasAS400.toString(),
					new TypeReference<ResponseAS400<DinBodyResponseCalcularBcnams062>>() {
					});
		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e);
		}

	}

	// asignarDatosResponse
	private ResponseMs<DinBodyResponseCalcularAbono> asignarDatosResponse(
			ResponseAS400<DinBodyResponseCalcularBcnams062> salidaAS400, RequestMs<DinBodyRequestCalcularAbono> entrada)
			throws AbstractMsExcepcion {

		ResponseMs<DinBodyResponseCalcularAbono> responseSalida = new ResponseMs<>(entrada.getDinHeader());
		responseSalida.getDinHeader().setHoraTransaccion(salidaAS400.getDinError().getFecha());

		if (salidaAS400.getDinBody().getBcnams062CalcularSalida() != null) {
			if (salidaAS400.getDinBody().getBcnams062CalcularSalida().getCodigoTransaccion().equals("DPA014") ||
				salidaAS400.getDinBody().getBcnams062CalcularSalida().getCodigoTransaccion().equals("") ||
					salidaAS400.getDinBody().getBcnams062CalcularSalida().getCodigoTransaccion().equals("0")) {

				responseSalida.setDinBody(this.armarBodyResponseSalida(salidaAS400));
				responseSalida.setDinError(this.obtenerDatosErrorResponse(salidaAS400));
				
				responseSalida.setIDinError(generarRespuestaExitosa());
				
			} else {
				
				String codigoErrorRespuesta = salidaAS400.getDinBody().getBcnams062CalcularSalida().getCodigoTransaccion();
				String mensajeErrorRespuesta = salidaAS400.getDinBody().getBcnams062CalcularSalida().getDescripcionEstado();
				
				throw new MicroservicioError(CODIGO_AS400_DEFAULT, "AS400", mensajeErrorRespuesta, codigoErrorRespuesta);
			}
			
		} else {
			throw new MicroservicioError(CODIGO_AS400_DEFAULT, "AS400", MENSAJE_AS400_DEFAULT, "");
		}
		return responseSalida;

	}

	// armarBodyResponseSalida
	private DinBodyResponseCalcularAbono armarBodyResponseSalida(ResponseAS400<DinBodyResponseCalcularBcnams062> salidaAS400) {

		DinBodyResponseCalcularAbono dinBodyResponseSalida = new DinBodyResponseCalcularAbono();

		dinBodyResponseSalida.setListaDiferidosCalcularAbonos(armarListaCalcularAbonoSalida(salidaAS400));

		return dinBodyResponseSalida;
	}
	
	//armarListaCalcularAbonoSalida
		private List<DiferidoAbonoCalcularResponse> armarListaCalcularAbonoSalida(ResponseAS400<DinBodyResponseCalcularBcnams062> salidaAS400) {
			List<DiferidoAbonoCalcularResponse> listaCalcularAbono = new ArrayList<>();

			salidaAS400.getDinBody().getBcnams062CalcularSalida().getListaDiferidosCalcularAbonos().stream().forEach(c -> {

				DiferidoAbonoCalcularResponse listaCalculoAbono = new DiferidoAbonoCalcularResponse();
				
				listaCalculoAbono.setNumeroTarjetaDiferido(cifradoRespuesta.cifrarDatos(c.getCalcularBcnams062().getNumeroTarjetaDiferido().toString()));
				listaCalculoAbono.setCodigoEstablecimiento(c.getCalcularBcnams062().getCodigoEstablecimiento());
				listaCalculoAbono.setNombreEstablecimiento(c.getCalcularBcnams062().getNombreEstablecimiento());
				listaCalculoAbono.setNumeroBoleta(c.getCalcularBcnams062().getNumeroBoleta().toString());
				listaCalculoAbono.setNumeroRecap(c.getCalcularBcnams062().getNumeroRecap().toString());
				listaCalculoAbono.setNumeroVale(c.getCalcularBcnams062().getNumeroVale().toString());
				listaCalculoAbono.setFechaVale(c.getCalcularBcnams062().getFechaVale().toString());
				listaCalculoAbono.setCodigoAjuste(c.getCalcularBcnams062().getCodigoAjuste().toString());
				listaCalculoAbono.setMontoAbono(c.getCalcularBcnams062().getMontoAbono().setScale(2, RoundingMode.HALF_UP).toString());
				listaCalculoAbono.setValorTotalDiferido(c.getCalcularBcnams062().getValorTotalDiferido().setScale(2, RoundingMode.HALF_UP).toString());
				listaCalculoAbono.setSaldoPendienteFecha(c.getCalcularBcnams062().getSaldoPendienteFecha().setScale(2, RoundingMode.HALF_UP).toString());
				listaCalculoAbono.setValorCuota(c.getCalcularBcnams062().getValorCuota().setScale(2, RoundingMode.HALF_UP).toString());
				listaCalculoAbono.setNumeroCuotaPendiente(c.getCalcularBcnams062().getNumeroCuotaPendiente().toString());
				listaCalculoAbono.setNumeroTotalCuotas(c.getCalcularBcnams062().getNumeroTotalCuotas().toString());
				listaCalculoAbono.setCodigoMoneda(c.getCalcularBcnams062().getCodigoMoneda().toString());
				listaCalculoAbono.setTipoDiferido(c.getCalcularBcnams062().getTipoDiferido().toString());
				listaCalculoAbono.setCodigoUnico(c.getCalcularBcnams062().getCodigoUnico().toString());
				listaCalculoAbono.setSaldoPendiente(c.getCalcularBcnams062().getSaldoPendiente().setScale(2, RoundingMode.HALF_UP).toString());
				listaCalculoAbono.setSaldoPendienteAbono(c.getCalcularBcnams062().getSaldoPendienteAbono().setScale(2, RoundingMode.HALF_UP).toString());
				listaCalculoAbono.setValorCuotaAbono(c.getCalcularBcnams062().getValorCuotaAbono().setScale(2, RoundingMode.HALF_UP).toString());
				
				listaCalcularAbono.add(listaCalculoAbono);
			});

			return listaCalcularAbono;
		}

	// armarListaDiferidosAbonoCalcular
	private List<DiferidosAbonoCalcularEntrada> armarListaDiferidosAbonoCalcular(
			RequestMs<DinBodyRequestCalcularAbono> entrada) {
		List<DiferidosAbonoCalcularEntrada> listaDiferidosAbonoCalcular = new ArrayList<>();

		entrada.getDinBody().getListaDiferidosCalcularAbonos().stream().forEach(c -> {

			DiferidosAbonoCalcularEntrada diferidosAbonoEntrada = new DiferidosAbonoCalcularEntrada();
		
			diferidosAbonoEntrada.setNumeroTarjetaDiferido(new BigDecimal(desencriptarTarjeta(entrada, c.getNumeroTarjetaDiferido())));
			diferidosAbonoEntrada.setCodigoEstablecimiento(c.getCodigoEstablecimiento());
			diferidosAbonoEntrada.setNombreEstablecimiento(c.getNombreEstablecimiento());
			diferidosAbonoEntrada.setNumeroBoleta(new BigDecimal(c.getNumeroBoleta()));
			diferidosAbonoEntrada.setNumeroRecap(new BigDecimal(c.getNumeroRecap()));
			diferidosAbonoEntrada.setNumeroVale(new BigDecimal(c.getNumeroVale()));
			diferidosAbonoEntrada.setFechaVale(new BigDecimal(c.getFechaVale()));
			diferidosAbonoEntrada.setCodigoAjuste(new BigDecimal(c.getCodigoAjuste()));
			diferidosAbonoEntrada.setMontoAbono(new BigDecimal(c.getMontoAbono()));
			diferidosAbonoEntrada.setValorTotalDiferido(new BigDecimal(c.getValorTotalDiferido()));
			diferidosAbonoEntrada.setSaldoPendienteFecha(new BigDecimal(c.getSaldoPendienteFecha()));
			diferidosAbonoEntrada.setValorCuota(new BigDecimal(c.getValorCuota()));
			diferidosAbonoEntrada.setNumeroCuotaPendiente(new BigDecimal(c.getNumeroCuotaPendiente()));
			diferidosAbonoEntrada.setNumeroTotalCuotas(new BigDecimal(c.getNumeroTotalCuotas()));
			diferidosAbonoEntrada.setCodigoMoneda(new BigDecimal(c.getCodigoMoneda()));
			diferidosAbonoEntrada.setTipoDiferido(c.getTipoDiferido());
			diferidosAbonoEntrada.setCodigoUnico(new BigDecimal(c.getCodigoUnico()));
			diferidosAbonoEntrada.setSaldoPendiente(new BigDecimal(c.getSaldoPendiente()));
			diferidosAbonoEntrada.setSaldoPendienteAbono(new BigDecimal("0"));
			diferidosAbonoEntrada.setValorCuotaAbono(new BigDecimal("0"));

			listaDiferidosAbonoCalcular.add(diferidosAbonoEntrada);
		
		});

		return completarListaDiferidosAbonoCalcular(listaDiferidosAbonoCalcular);

	}
	
	//completarListaDiferidosAbonoCalcular
	private List<DiferidosAbonoCalcularEntrada> completarListaDiferidosAbonoCalcular(List<DiferidosAbonoCalcularEntrada> listaDiferidosAbonoCalcular) {
        Integer tamanoListaDiferidosAbono = listaDiferidosAbonoCalcular.size();
        
        List<DiferidosAbonoCalcularEntrada> listaVaciaDiferidosAbono = armarListaVaciaDiferidosAbonoCalcular(tamanoListaDiferidosAbono, INDEXFIN);
        
        return Stream.concat(listaDiferidosAbonoCalcular.stream(), listaVaciaDiferidosAbono.stream()).collect(Collectors.toList());
    }

	// armarListaVaciaDiferidosAbonoCalcular
	private List<DiferidosAbonoCalcularEntrada> armarListaVaciaDiferidosAbonoCalcular(Integer indexInicio, Integer indexFin) {
		List<DiferidosAbonoCalcularEntrada> listaDiferidosAbonoEntrada = new ArrayList<>();

		IntStream streams = IntStream.range(indexInicio, indexFin);

		streams.forEach(c -> {
			DiferidosAbonoCalcularEntrada diferidoAbonoEntrada = new DiferidosAbonoCalcularEntrada();
			diferidoAbonoEntrada.setNumeroTarjetaDiferido(new BigDecimal(0));
			diferidoAbonoEntrada.setCodigoEstablecimiento("");
			diferidoAbonoEntrada.setNombreEstablecimiento("");
			diferidoAbonoEntrada.setNumeroBoleta(new BigDecimal(0));
			diferidoAbonoEntrada.setNumeroRecap(new BigDecimal(0));
			diferidoAbonoEntrada.setNumeroVale(new BigDecimal(0));
			diferidoAbonoEntrada.setFechaVale(new BigDecimal(0));
			diferidoAbonoEntrada.setCodigoAjuste(new BigDecimal(0));
			diferidoAbonoEntrada.setMontoAbono(new BigDecimal(0));
			diferidoAbonoEntrada.setValorTotalDiferido(new BigDecimal(0));
			diferidoAbonoEntrada.setSaldoPendienteFecha(new BigDecimal(0));
			diferidoAbonoEntrada.setValorCuota(new BigDecimal(0));
			diferidoAbonoEntrada.setNumeroCuotaPendiente(new BigDecimal(0));
			diferidoAbonoEntrada.setNumeroTotalCuotas(new BigDecimal(0));
			diferidoAbonoEntrada.setCodigoMoneda(new BigDecimal(0));
			diferidoAbonoEntrada.setTipoDiferido("");
			diferidoAbonoEntrada.setCodigoUnico(new BigDecimal(0));
			diferidoAbonoEntrada.setSaldoPendiente(new BigDecimal(0));
			diferidoAbonoEntrada.setSaldoPendienteAbono(new BigDecimal(0));
			diferidoAbonoEntrada.setValorCuotaAbono(new BigDecimal(0));

			listaDiferidosAbonoEntrada.add(diferidoAbonoEntrada);
		});

		return listaDiferidosAbonoEntrada;

	}
		
	// obtenerDatosErrorResponse
	private ErrorMs obtenerDatosErrorResponse(ResponseAS400<DinBodyResponseCalcularBcnams062> salidaAS400Error) {
		ErrorMs dinError = new ErrorMs();
		dinError.setTipo(salidaAS400Error.getDinError().getTipo());
		dinError.setFecha(salidaAS400Error.getDinError().getFecha());
		dinError.setOrigen(salidaAS400Error.getDinError().getOrigen());
		dinError.setCodigo(salidaAS400Error.getDinBody().getBcnams062CalcularSalida().getCodigoTransaccion());
		dinError.setCodigoErrorProveedor(salidaAS400Error.getDinError().getCodigoErrorProveedor());
		dinError.setMensaje(salidaAS400Error.getDinBody().getBcnams062CalcularSalida().getDescripcionEstado());
		dinError.setDetalle(salidaAS400Error.getDinError().getDetalle());

		return dinError;
	}
	
	//generarRespuestaExitosa
	private ErrorMs generarRespuestaExitosa() {
		ErrorMs dinError = new ErrorMs();
		dinError.setTipo(TIPO_RESPUESTA_EXITOSA);
		dinError.setFecha(Instant.now().toString());
		dinError.setOrigen(ORIGEN_RESPUESTA_EXITOSA);
		dinError.setCodigo(CODIGO_RESPUESTA_EXITOSA);
		dinError.setCodigoErrorProveedor("");
		dinError.setMensaje(MENSAJE_RESPUESTA_EXITOSA);
		dinError.setDetalle(DETALLE_RESPUESTA_EXITOSA);

		return dinError;
	}
		
	//Desencriptar_Tarjeta
	private String desencriptarTarjeta(RequestMs<DinBodyRequestCalcularAbono> command, String numeroTarjeta){

		String tarjeta = "";

		if(command.getDinHeader().getLlaveSimetrica().isEmpty() || command.getDinHeader().getLlaveSimetrica().isBlank() || command.getDinHeader().getLlaveSimetrica() == null){
			tarjeta = cifradoEntrada.decifrarDatos(numeroTarjeta);
		} else {
			tarjeta = cifradoEntrada.decifrarDatosV2(numeroTarjeta, command.getDinHeader().getCanalId(), command.getDinHeader().getAplicacionId(), command.getDinHeader().getLlaveSimetrica());
		}

		if(tarjeta.length() > 20 || tarjeta.length() == 0){
			throw new MicroservicioError("9999", "Error al desencriptar tarjeta");
		}

		LOGGER.info("TARJETA: " + tarjeta);

		return tarjeta;

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/repository/ConsultarAbonoRepository.java`

**Size**: 15,809 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.repository;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.inject.RestClient;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import ec.com.dinersclub.dddmodules.domain.consultar.model.DiferidoAbonoConsultarResponse;
import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyRequestConsultarAbono;
import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyResponseConsultarAbono;
import ec.com.dinersclub.dddmodules.infrastructure.consultar.model.Bcnams062ConsultarEntrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultar.model.DinBodyRequestConsultarBcnams062;
import ec.com.dinersclub.dddmodules.infrastructure.consultar.model.DinBodyResponseConsultarBcnams062;
import ec.com.dinersclub.dddmodules.infrastructure.criptografia.CifradoEntrada;
import ec.com.dinersclub.dddmodules.infrastructure.criptografia.CifradoRespuesta;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.UtilitariosExt;
import ec.com.dinersclub.dddmodules.infrastructure.propiedades.Bcnams062Properties;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.As400Gestor;
import ec.com.dinersclub.dto.ErrorMs;
import ec.com.dinersclub.dto.FactoryAS400;
import ec.com.dinersclub.dto.HeaderAS400;
import ec.com.dinersclub.dto.RequestAS400;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

import org.jboss.logging.Logger;

@ApplicationScoped
public class ConsultarAbonoRepository {

	@Inject
	@RestClient
	As400Gestor conectorAs400;

	@Inject
	Bcnams062Properties bcnams062Properties;

	@Inject
	CifradoEntrada cifradoEntrada;

	@Inject
	CifradoRespuesta cifradoRespuesta;

	ObjectMapper mapper;

	// Declaracion_Constantes
	private static final String CODIGO_AS400_DEFAULT = "9999";
	private static final String MENSAJE_AS400_DEFAULT = "Error Interno del servicio AS400";
	private static final String TIPO_RESPUESTA_EXITOSA = "N";
	private static final String ORIGEN_RESPUESTA_EXITOSA = "MS";
	private static final String CODIGO_RESPUESTA_EXITOSA = "0000";
	private static final String MENSAJE_RESPUESTA_EXITOSA = "Consulta Exitosa";
	private static final String DETALLE_RESPUESTA_EXITOSA = "OK";
	private static final String NO_EXISTE_DIFERIDOS = "DPA025";
	private static final String OPCION_INACTIVA = "DPA006";
	private static final String TARJETA_SALDO_VENCIDO = "DPA080";

	private static final Logger LOGGER = Logger.getLogger(ConsultarAbonoRepository.class);

	public ConsultarAbonoRepository() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	public ResponseMs<DinBodyResponseConsultarAbono> consultarAbono(RequestMs<DinBodyRequestConsultarAbono> entrada)
			throws AbstractMsExcepcion {

		String tarjetaEnClaro = "";
		ResponseAS400<DinBodyResponseConsultarBcnams062> responseBcnams062;

		HeaderAS400 header = new FactoryAS400().mapearDinHeader(entrada.getDinHeader());
		header.setComandoRPG(bcnams062Properties.getComandoRPG());
		header.setHostname(bcnams062Properties.getHostname());
		header.setLibraryList(bcnams062Properties.getLibraryList());
		header.setLimpiarCache(bcnams062Properties.getLimpiarCache());
		header.setModuloRPG(bcnams062Properties.getModuloRPG());
		header.setPrograma(bcnams062Properties.getProgramaConsultarAbono());
		header.setRutaPath(bcnams062Properties.getRutaPath());

		DinBodyRequestConsultarBcnams062 dinBody = new DinBodyRequestConsultarBcnams062();
		Bcnams062ConsultarEntrada bcnams062Entrada = new Bcnams062ConsultarEntrada();

		// Seteo_Entidad
		if (entrada.getDinBody().getEntidad() != null || entrada.getDinBody().getEntidad() != "") {

			bcnams062Entrada.setEntidad(entrada.getDinBody().getEntidad().trim());
		}

		// Seteo_Marca
		if (entrada.getDinBody().getMarca() != null || entrada.getDinBody().getMarca() != "") {

			bcnams062Entrada.setMarca(entrada.getDinBody().getMarca().trim());
		}

		// Seteo_Numero_Tipo_Tarjeta
		if (entrada.getDinBody().getTipoTarjeta() != null || entrada.getDinBody().getTipoTarjeta() != "") {

			bcnams062Entrada.setTipoTarjeta(entrada.getDinBody().getTipoTarjeta());
		}

		// Seteo_Numero_Tarjeta_en_Claro
		if (entrada.getDinBody().getNumeroTarjeta() != null || entrada.getDinBody().getNumeroTarjeta() != "") {

			tarjetaEnClaro = desencriptarTarjeta(entrada, entrada.getDinBody().getNumeroTarjeta());
			bcnams062Entrada.setNumeroTarjeta(new BigDecimal(tarjetaEnClaro));
		}

		// Seteo_Numero_Identificación
		if (entrada.getDinBody().getNumeroIdentificacion() != null
				|| entrada.getDinBody().getNumeroIdentificacion() != "") {

			bcnams062Entrada.setNumeroIdentificacion(entrada.getDinBody().getNumeroIdentificacion());
		}

		// Seteo_Filtro_Busqueda
		if (entrada.getDinBody().getFiltroBusqueda() != null || entrada.getDinBody().getNumeroIdentificacion() != "") {

			bcnams062Entrada.setFiltroBusqueda(entrada.getDinBody().getFiltroBusqueda());
		} else {

			bcnams062Entrada.setFiltroBusqueda("");
		}

		// Seteo_Cantidad Registros_HEADER
		if (!Objects.isNull(entrada.getDinHeader().getPaginado())) {

			bcnams062Entrada
					.setCantidadRegistros(new BigDecimal(entrada.getDinHeader().getPaginado().getCantRegistros()));
		}

		// Seteo_Pagina Actual HEADER
		if (!Objects.isNull(entrada.getDinHeader().getPaginado())) {

			bcnams062Entrada
					.setNumeroPaginaActual(new BigDecimal(entrada.getDinHeader().getPaginado().getNumPagActual()));
		}

		dinBody.setBcnams062ConsultarEntrada(bcnams062Entrada);
		RequestAS400<DinBodyRequestConsultarBcnams062> requestAS400 = new RequestAS400<>(header, dinBody);

		Response respuestaAS400 = conectorAs400.ejecutar(UtilitariosExt.convertirObjetToString(requestAS400));

		responseBcnams062 = procesarRespuestaAS400(respuestaAS400.readEntity(ObjectNode.class));

		return this.asignarDatosResponse(responseBcnams062, entrada);
	}

	// procesarRespuestaAS400
	private ResponseAS400<DinBodyResponseConsultarBcnams062> procesarRespuestaAS400(ObjectNode respuetasAS400)
			throws AbstractMsExcepcion {
		try {
			return mapper.readValue(respuetasAS400.toString(),
					new TypeReference<ResponseAS400<DinBodyResponseConsultarBcnams062>>() {
					});
		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e);
		}

	}

	// asignarDatosResponse
	private ResponseMs<DinBodyResponseConsultarAbono> asignarDatosResponse(
			ResponseAS400<DinBodyResponseConsultarBcnams062> salidaAS400,
			RequestMs<DinBodyRequestConsultarAbono> entrada) throws AbstractMsExcepcion {

		ResponseMs<DinBodyResponseConsultarAbono> responseSalida = new ResponseMs<>(entrada.getDinHeader());
		responseSalida.getDinHeader().setHoraTransaccion(salidaAS400.getDinError().getFecha());

		if (!Objects.isNull(salidaAS400.getDinBody().getBcnams062ConsultarSalida() != null)) {
			if (salidaAS400.getDinBody().getBcnams062ConsultarSalida().getCodigoError().equals("")
					|| salidaAS400.getDinBody().getBcnams062ConsultarSalida().getCodigoError().equals("0")) {

				responseSalida.setDinBody(this.armarBodyResponseSalida(salidaAS400));
				responseSalida.setDinError(this.obtenerDatosErrorResponse(salidaAS400));
				responseSalida.getDinHeader().getPaginado().setNumTotalPag(Integer
						.parseInt(salidaAS400.getDinBody().getBcnams062ConsultarSalida().getNumeroTotalPaginas()));
				responseSalida.setIDinError(generarRespuestaExitosa());

			} else {

				String mensajeErrorRespuesta = salidaAS400.getDinBody().getBcnams062ConsultarSalida()
						.getDescripcionError();
				String codigoErrorRespuesta = salidaAS400.getDinBody().getBcnams062ConsultarSalida().getCodigoError();

				if (salidaAS400.getDinBody().getBcnams062ConsultarSalida().getCodigoError().equals("DPA025")) {

					throw new MicroservicioError(NO_EXISTE_DIFERIDOS, "AS400", mensajeErrorRespuesta,
							codigoErrorRespuesta);

				} else if (salidaAS400.getDinBody().getBcnams062ConsultarSalida().getCodigoError().equals("DPA006")) {

					throw new MicroservicioError(OPCION_INACTIVA, "AS400", mensajeErrorRespuesta, codigoErrorRespuesta);

				} else if (salidaAS400.getDinBody().getBcnams062ConsultarSalida().getCodigoError().equals("DPA080")) {

					throw new MicroservicioError(TARJETA_SALDO_VENCIDO, "AS400", mensajeErrorRespuesta,
							codigoErrorRespuesta);

				} else {

					throw new MicroservicioError(CODIGO_AS400_DEFAULT, "AS400", mensajeErrorRespuesta,
							codigoErrorRespuesta);
				}
			}

		} else {
			throw new MicroservicioError(CODIGO_AS400_DEFAULT, "AS400", MENSAJE_AS400_DEFAULT, "");
		}
		return responseSalida;

	}

	// armarBodyResponseSalida
	private DinBodyResponseConsultarAbono armarBodyResponseSalida(
			ResponseAS400<DinBodyResponseConsultarBcnams062> salidaAS400) {

		DinBodyResponseConsultarAbono dinBodyResponseSalida = new DinBodyResponseConsultarAbono();

		dinBodyResponseSalida
				.setUsuarioGenerico(salidaAS400.getDinBody().getBcnams062ConsultarSalida().getUsuarioGenerico());
		dinBodyResponseSalida.setUrlImagen(UtilitariosExt
				.validarNulosString(salidaAS400.getDinBody().getBcnams062ConsultarSalida().getUrlImagen()));
		dinBodyResponseSalida.setListaDiferidosAbonar(armarListaConsultaAbono(salidaAS400));

		return dinBodyResponseSalida;
	}

	// armarListaPlazos
	private List<DiferidoAbonoConsultarResponse> armarListaConsultaAbono(
			ResponseAS400<DinBodyResponseConsultarBcnams062> salidaAS400) {
		List<DiferidoAbonoConsultarResponse> listaConsultarAbono = new ArrayList<>();

		salidaAS400.getDinBody().getBcnams062ConsultarSalida().getListaDiferidosAbonar().stream().forEach(c -> {

			DiferidoAbonoConsultarResponse listaConsultaAbono = new DiferidoAbonoConsultarResponse();

			listaConsultaAbono.setNombreProducto(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNombreProducto()));
			listaConsultaAbono
					.setTipoTarjeta(UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getTipoTarjeta()));
			listaConsultaAbono.setNumeroTarjeta(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNumeroTarjetaEnmascarada()));
			listaConsultaAbono.setNumeroTarjetaBandera(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNumeroTarjetaEnmascaradaBandera()));
			listaConsultaAbono
					.setNombreTarjeta(UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNombreTarjeta()));
			listaConsultaAbono.setNombreEstablecimiento(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNombreEstablecimiento()));
			listaConsultaAbono.setValorTotalDiferido(UtilitariosExt.validarNulosString(c.getConsultarBcnams062()
					.getValorTotalDiferido().setScale(2, RoundingMode.HALF_UP).toString().toString()));
			listaConsultaAbono.setValorCuota(UtilitariosExt.validarNulosString(new BigDecimal(
					c.getConsultarBcnams062().getValorCuota().setScale(2, RoundingMode.HALF_UP).toString())
					.toString()));
			listaConsultaAbono.setNumeroCuotasPendientes(UtilitariosExt
					.validarNulosString(c.getConsultarBcnams062().getNumeroCuotasPendientes().toString()));
			listaConsultaAbono.setNumeroTotalCuotas(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNumeroTotalCuotas().toString()));
			listaConsultaAbono.setSaldoPendienteFecha(UtilitariosExt.validarNulosString(new BigDecimal(
					c.getConsultarBcnams062().getSaldoPendienteFecha().setScale(2, RoundingMode.HALF_UP).toString())
					.toString()));
			listaConsultaAbono.setNumeroTarjetaDiferido(UtilitariosExt.validarNulosString(
					cifradoRespuesta.cifrarDatos(c.getConsultarBcnams062().getNumeroTarjetaDiferido().toString())));
			listaConsultaAbono.setCodigoEstablecimiento(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getCodigoEstablecimiento()));
			listaConsultaAbono.setNumeroBoleta(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNumeroBoleta().toString()));
			listaConsultaAbono.setNumeroRecap(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNumeroRecap().toString()));
			listaConsultaAbono.setNumeroVale(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getNumeroVale().toString()));
			listaConsultaAbono.setFechaVale(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getFechaVale().toString()));
			listaConsultaAbono.setCodigoAjuste(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getCodigoAjuste().toString()));
			listaConsultaAbono.setCodigoMoneda(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getCodigoMoneda().toString()));
			listaConsultaAbono
					.setTipoDiferido(UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getTipoDiferido()));
			listaConsultaAbono.setCodigoUnico(
					UtilitariosExt.validarNulosString(c.getConsultarBcnams062().getCodigoUnico().toString()));
			listaConsultaAbono.setSaldoPendiente(UtilitariosExt.validarNulosString(new BigDecimal(
					c.getConsultarBcnams062().getSaldoPendiente().setScale(2, RoundingMode.HALF_UP).toString())
					.toString()));

			listaConsultarAbono.add(listaConsultaAbono);
		});

		return listaConsultarAbono;
	}

	// obtenerDatosErrorResponse
	private ErrorMs obtenerDatosErrorResponse(ResponseAS400<DinBodyResponseConsultarBcnams062> salidaAS400Error) {
		ErrorMs dinError = new ErrorMs();
		dinError.setTipo(salidaAS400Error.getDinError().getTipo());
		dinError.setFecha(salidaAS400Error.getDinError().getFecha());
		dinError.setOrigen(salidaAS400Error.getDinError().getOrigen());
		dinError.setCodigo(salidaAS400Error.getDinBody().getBcnams062ConsultarSalida().getCodigoError());
		dinError.setCodigoErrorProveedor(salidaAS400Error.getDinError().getCodigoErrorProveedor());
		dinError.setMensaje(salidaAS400Error.getDinBody().getBcnams062ConsultarSalida().getDescripcionError());
		dinError.setDetalle(salidaAS400Error.getDinError().getDetalle());

		return dinError;
	}

	// generarRespuestaExitosa
	private ErrorMs generarRespuestaExitosa() {
		ErrorMs dinError = new ErrorMs();
		dinError.setTipo(TIPO_RESPUESTA_EXITOSA);
		dinError.setFecha(Instant.now().toString());
		dinError.setOrigen(ORIGEN_RESPUESTA_EXITOSA);
		dinError.setCodigo(CODIGO_RESPUESTA_EXITOSA);
		dinError.setCodigoErrorProveedor("");
		dinError.setMensaje(MENSAJE_RESPUESTA_EXITOSA);
		dinError.setDetalle(DETALLE_RESPUESTA_EXITOSA);

		return dinError;
	}

	// Desencriptar_Tarjeta
	private String desencriptarTarjeta(RequestMs<DinBodyRequestConsultarAbono> command, String numeroTarjeta) {

		String tarjeta = "";

		if (command.getDinHeader().getLlaveSimetrica().isEmpty() || command.getDinHeader().getLlaveSimetrica().isBlank()
				|| command.getDinHeader().getLlaveSimetrica() == null) {
			tarjeta = cifradoEntrada.decifrarDatos(numeroTarjeta);
		} else {
			tarjeta = cifradoEntrada.decifrarDatosV2(numeroTarjeta, command.getDinHeader().getCanalId(),
					command.getDinHeader().getAplicacionId(), command.getDinHeader().getLlaveSimetrica());
		}

		if (tarjeta.length() > 20 || tarjeta.length() == 0) {
			throw new MicroservicioError("9999", "Error al desencriptar tarjeta");
		}

		LOGGER.info("TARJETA: " + tarjeta);

		return tarjeta;

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/repository/GenerarAbonoRepository.java`

**Size**: 25,842 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.repository;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Objects;
import java.util.stream.Collectors;
import java.util.stream.IntStream;
import java.util.stream.Stream;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import javax.ws.rs.core.Response;

import ec.com.dinersclub.dddmodules.infrastructure.events.reverso.IReversoT24;
import ec.com.dinersclub.dddmodules.infrastructure.events.reverso.ReversoT24Request;
import ec.com.dinersclub.dddmodules.infrastructure.service.AsentarPagoTarjetasGrpcService;
import org.eclipse.microprofile.rest.client.inject.RestClient;
import org.jboss.logging.Logger;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import ec.com.dinersclub.dddmodules.domain.generar.model.DiferidoAbonoGenerarResponse;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyResponseGenerarAbono;
import ec.com.dinersclub.dddmodules.infrastructure.crearcaso.model.DinBodyRequestCreaCasoPS;
import ec.com.dinersclub.dddmodules.infrastructure.criptografia.CifradoEntrada;
import ec.com.dinersclub.dddmodules.infrastructure.criptografia.CifradoRespuesta;
import ec.com.dinersclub.dddmodules.infrastructure.events.crearcasops.CrearCasoPSManager;
import ec.com.dinersclub.dddmodules.infrastructure.events.notificar.NotificarAbonoManager;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.UtilitariosExt;
import ec.com.dinersclub.dddmodules.infrastructure.generar.model.Bcnams062GenerarEntrada;
import ec.com.dinersclub.dddmodules.infrastructure.generar.model.DiferidosAbonoGenerarEntrada;
import ec.com.dinersclub.dddmodules.infrastructure.generar.model.DinBodyRequestGenerarBcnams062;
import ec.com.dinersclub.dddmodules.infrastructure.generar.model.DinBodyResponseGenerarBcnams062;
import ec.com.dinersclub.dddmodules.infrastructure.propiedades.Bcnams062Properties;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.As400Gestor;
import ec.com.dinersclub.dddmodules.infrastructure.service.TransferenciaFondosGrpcService;
import ec.com.dinersclub.dddmodules.infrastructure.transferencia.fondos.model.DinBodyResponseTransferenciaFondos;
import ec.com.dinersclub.dto.ErrorMs;
import ec.com.dinersclub.dto.FactoryAS400;
import ec.com.dinersclub.dto.HeaderAS400;
import ec.com.dinersclub.dto.RequestAS400;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

@ApplicationScoped
public class GenerarAbonoRepository {

	@Inject
	@RestClient
	As400Gestor conectorAs400;

	@Inject
	Bcnams062Properties bcnams062Properties;

	@Inject
	CifradoEntrada cifradoEntrada;

	@Inject
	CifradoRespuesta cifradoRespuesta;

	@Inject
	TransferenciaFondosGrpcService transferenciaFondosGrpcService;

	@Inject
	CrearCasoPSManager iCreacionCasosPSManager;

	@Inject
	NotificarAbonoManager iNotificarAbonoManager;

	@Inject
	IReversoT24 iReversoT24;

	@Inject
	AsentarPagoTarjetasGrpcService asentarPagoTarjetasGrpcService;

	ObjectMapper mapper;

	// Declaracion_Constantes
	private static final String CODIGO_AS400_DEFAULT = "9999";
	private static final String MENSAJE_AS400_DEFAULT = "Error Interno del servicio AS400";
	private static final Integer INDEXINICIO = 0;
	private static final Integer INDEXFIN = 20;
	private static final String TIPO_RESPUESTA_EXITOSA = "N";
	private static final String ORIGEN_RESPUESTA_EXITOSA = "MS";
	private static final String CODIGO_RESPUESTA_EXITOSA = "0000";
	private static final String MENSAJE_RESPUESTA_EXITOSA = "Abono Exitoso";
	private static final String DETALLE_RESPUESTA_EXITOSA = "OK";

	ResponseMs<DinBodyResponseTransferenciaFondos> respuestaAsentarT24;

	private static final Logger LOGGER = Logger.getLogger(GenerarAbonoRepository.class);

	public GenerarAbonoRepository() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	public ResponseMs<DinBodyResponseGenerarAbono> generarAbono(RequestMs<DinBodyRequestGenerarAbono> entrada)
			throws AbstractMsExcepcion {

		// Llamada TransferenciaFondos GRPC

		try {

			if (entrada.getDinBody().getPagoBancoDiners().equals("true")) {

				respuestaAsentarT24 = transferenciaFondosGrpcService.pagoTransferencia(entrada);

				if (respuestaAsentarT24.getDinBody() == null) {

					entrada.getDinBody().setPagoBancoDiners("false");
				}

				this.ejecutarTransversales(entrada, respuestaAsentarT24);

			}

		} catch (Exception e) {

			entrada.getDinBody().setPagoBancoDiners("false");
			
			/*
			 * throw new MicroservicioError(CODIGO_AS400_DEFAULT, e.getMessage(),
			 * "Operación fallida pero se realizó reverso " +
			 * UtilitariosExt.validarNulosString(entrada.getDinBody().getPi()));
			 */
		}

		// Llamada_AS400_BCNAMS062
		String tarjetaEnClaro = "";
		ResponseAS400<DinBodyResponseGenerarBcnams062> responseBcnams062;

		HeaderAS400 header = new FactoryAS400().mapearDinHeader(entrada.getDinHeader());
		header.setComandoRPG(bcnams062Properties.getComandoRPG());
		header.setHostname(bcnams062Properties.getHostname());
		header.setLibraryList(bcnams062Properties.getLibraryList());
		header.setLimpiarCache(bcnams062Properties.getLimpiarCache());
		header.setModuloRPG(bcnams062Properties.getModuloRPG());
		header.setPrograma(bcnams062Properties.getProgramaGrabarAbono());
		header.setRutaPath(bcnams062Properties.getRutaPath());

		DinBodyRequestGenerarBcnams062 dinBody = new DinBodyRequestGenerarBcnams062();
		Bcnams062GenerarEntrada bcnams062Entrada = new Bcnams062GenerarEntrada();

		// Seteo_Entidad
		if (entrada.getDinBody().getEntidad() != null || entrada.getDinBody().getEntidad() != "") {

			bcnams062Entrada.setEntidad(entrada.getDinBody().getEntidad().trim());
		}

		// Seteo_Marca
		if (entrada.getDinBody().getMarca() != null || entrada.getDinBody().getMarca() != "") {

			bcnams062Entrada.setMarca(entrada.getDinBody().getMarca().trim());
		}

		// Seteo_Tipo_Tarjeta
		if (entrada.getDinBody().getTipoTarjeta() != null || entrada.getDinBody().getTipoTarjeta() != "") {

			bcnams062Entrada.setTipoTarjeta(entrada.getDinBody().getTipoTarjeta().trim());
		}

		// Seteo_Numero_Tarjeta_en_Claro
		if (entrada.getDinBody().getNumeroTarjeta() != null || entrada.getDinBody().getNumeroTarjeta() != "") {

			tarjetaEnClaro = desencriptarTarjeta(entrada, entrada.getDinBody().getNumeroTarjeta());
			bcnams062Entrada.setNumeroTarjeta(new BigDecimal(tarjetaEnClaro));
		}

		// Seteo_Tipo_Numero_Identidficacion
		if (entrada.getDinBody().getNumeroIdentificacion() != null
				|| entrada.getDinBody().getNumeroIdentificacion() != "") {

			bcnams062Entrada.setNumeroIdentificacion(entrada.getDinBody().getNumeroIdentificacion().trim());
		}

		// Seteo_Usuario_Generico
		if (entrada.getDinBody().getUsuarioGenerico() != null || entrada.getDinBody().getUsuarioGenerico() != "") {

			if (entrada.getDinBody().getUsuarioGenerico().length() > 10) {
				bcnams062Entrada.setUsuarioGenerico(entrada.getDinBody().getUsuarioGenerico().trim().substring(0, 10));
			} else {
				bcnams062Entrada.setUsuarioGenerico(entrada.getDinBody().getUsuarioGenerico().trim());
			}
		}

		// Seteo_Usuario_Biometrico
		if (entrada.getDinBody().getUsuarioBiometrico() != null || entrada.getDinBody().getUsuarioBiometrico() != "") {

			if (entrada.getDinBody().getUsuarioBiometrico().length() > 16) {

				bcnams062Entrada
						.setUsuarioBiometrico(entrada.getDinBody().getUsuarioBiometrico().trim().substring(0, 16));

			} else {

				bcnams062Entrada.setUsuarioBiometrico(entrada.getDinBody().getUsuarioBiometrico().trim());
			}
		}

		// Seteo_Lista_Consumos_Diferidos_Abonar
		if (Objects.isNull(entrada.getDinBody().getListaDiferidosAbonar())) {

			bcnams062Entrada.setListaDiferidosAbonar(armarListaVaciaDiferidosAbono(INDEXINICIO, INDEXFIN));

		} else {

			bcnams062Entrada.setListaDiferidosAbonar(armarListaDiferidosAbono(entrada));
		}

		dinBody.setBcnams062GenerarEntrada(bcnams062Entrada);
		RequestAS400<DinBodyRequestGenerarBcnams062> requestAS400 = new RequestAS400<>(header, dinBody);

		Response respuestaAS400 = conectorAs400.ejecutar(UtilitariosExt.convertirObjetToString(requestAS400));

		responseBcnams062 = procesarRespuestaAS400(respuestaAS400.readEntity(ObjectNode.class));

		return this.asignarDatosResponse(responseBcnams062, entrada);
	}

	private void ejecutarTransversales(RequestMs<DinBodyRequestGenerarAbono> command,
			ResponseMs<DinBodyResponseTransferenciaFondos> respuestaAsentarT24) {
		if (respuestaAsentarT24.getDinBody() != null) {
			if (!respuestaAsentarT24.getDinBody().getCodTransaccion().equals("005")) {

				var asentarTarjeta = asentarPagoTarjetasGrpcService.consultarValidacion(command, respuestaAsentarT24.getDinBody().getReferencia());
				
				if (!asentarTarjeta.getDinError().getCodigo().equals("0000")) {
					
					command.getDinBody().setPagoBancoDiners("false");
					
				}
			}
		}
	}

	// procesarRespuestaAS400
	private ResponseAS400<DinBodyResponseGenerarBcnams062> procesarRespuestaAS400(ObjectNode respuetasAS400)
			throws AbstractMsExcepcion {
		try {
			return mapper.readValue(respuetasAS400.toString(),
					new TypeReference<ResponseAS400<DinBodyResponseGenerarBcnams062>>() {
					});
		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e);
		}

	}

	// asignarDatosResponse
	private ResponseMs<DinBodyResponseGenerarAbono> asignarDatosResponse(
			ResponseAS400<DinBodyResponseGenerarBcnams062> salidaAS400, RequestMs<DinBodyRequestGenerarAbono> entrada)
			throws AbstractMsExcepcion {

		ResponseMs<DinBodyResponseGenerarAbono> responseSalida = new ResponseMs<>(entrada.getDinHeader());

		if (salidaAS400.getDinBody().getBcnams062GenerarSalida() != null) {
			if (salidaAS400.getDinBody().getBcnams062GenerarSalida().getCodigoTransaccion().equals("DPA014")
					|| salidaAS400.getDinBody().getBcnams062GenerarSalida().getCodigoTransaccion().equals("")
					|| salidaAS400.getDinBody().getBcnams062GenerarSalida().getCodigoTransaccion().equals("0")) {

				responseSalida.setDinBody(this.armarBodyResponseSalida(salidaAS400));
				responseSalida.setDinError(this.obtenerDatosErrorResponse(salidaAS400));
				responseSalida.setIDinError(generarRespuestaExitosa());

				// Depositar_mensaje_Cola_CasoPS_inicio
				crearCasoEnPeopleSoft(entrada);
				// Depositar_mensaje_Cola_CasoPS_fin

				// Depositar_mensaje_Cola_Notificacion_inicio
				notificacionAbono(entrada);
				// Depositar_mensaje_Cola_Notificacion_fin

			} else {

				String codigoErrorRespuesta = salidaAS400.getDinBody().getBcnams062GenerarSalida()
						.getCodigoTransaccion();
				String mensajeErrorRespuesta = salidaAS400.getDinBody().getBcnams062GenerarSalida()
						.getDescripcionEstado();

				if (entrada.getDinBody().getPi() != null && !entrada.getDinBody().getPi().isEmpty()) {
					iReversoT24.publicar(
							new ReversoT24Request(entrada.getDinBody().getPi(), "msd-pro-tar-dc-abonos-diferidos",
									entrada.getDinHeader().getUsuario(), entrada.getDinHeader().getUuid()));
				}

				throw new MicroservicioError(CODIGO_AS400_DEFAULT, "AS400",
						"Operación fallida pero se realizó reverso - " + mensajeErrorRespuesta, codigoErrorRespuesta);
			}

		} else {

			if (entrada.getDinBody().getPi() != null && !entrada.getDinBody().getPi().isEmpty()) {
				iReversoT24
						.publicar(new ReversoT24Request(entrada.getDinBody().getPi(), "msd-pro-tar-dc-abonos-diferidos",
								entrada.getDinHeader().getUsuario(), entrada.getDinHeader().getUuid()));
			}

			throw new MicroservicioError(CODIGO_AS400_DEFAULT, "AS400",
					"Operación fallida pero se realizó reverso - " + MENSAJE_AS400_DEFAULT, "");
		}
		return responseSalida;

	}

	// armarBodyResponseSalida
	private DinBodyResponseGenerarAbono armarBodyResponseSalida(
			ResponseAS400<DinBodyResponseGenerarBcnams062> salidaAS400) {

		DinBodyResponseGenerarAbono dinBodyResponseSalida = new DinBodyResponseGenerarAbono();

		dinBodyResponseSalida.setListaDiferidosAbonar(armarListaGrabarAbonoSalida(salidaAS400));
		dinBodyResponseSalida.setCodigoTransaccion(UtilitariosExt
				.validarNulosString(salidaAS400.getDinBody().getBcnams062GenerarSalida().getCodigoTransaccion()));
		dinBodyResponseSalida.setDescripcionEstado(UtilitariosExt
				.validarNulosString(salidaAS400.getDinBody().getBcnams062GenerarSalida().getDescripcionEstado()));
		dinBodyResponseSalida.setFecha(
				UtilitariosExt.validarNulosString(salidaAS400.getDinBody().getBcnams062GenerarSalida().getFecha()));
		dinBodyResponseSalida.setHora(
				UtilitariosExt.validarNulosString(salidaAS400.getDinBody().getBcnams062GenerarSalida().getHora()));

		return dinBodyResponseSalida;
	}

	// armarListaGrabarAbonoSalida
	private List<DiferidoAbonoGenerarResponse> armarListaGrabarAbonoSalida(
			ResponseAS400<DinBodyResponseGenerarBcnams062> salidaAS400) {
		List<DiferidoAbonoGenerarResponse> listaGeneraAbono = new ArrayList<>();

		salidaAS400.getDinBody().getBcnams062GenerarSalida().getListaDiferidosAbonar().stream().forEach(c -> {

			DiferidoAbonoGenerarResponse listaGenerarAbono = new DiferidoAbonoGenerarResponse();

			listaGenerarAbono.setNumeroTarjetaDiferido(
					cifradoRespuesta.cifrarDatos(c.getGenerarBcnams062().getNumeroTarjetaDiferido().toString()));
			listaGenerarAbono.setCodigoEstablecimiento(c.getGenerarBcnams062().getCodigoEstablecimiento());
			listaGenerarAbono.setNombreEstablecimiento(c.getGenerarBcnams062().getNombreEstablecimiento());
			listaGenerarAbono.setNumeroBoleta(c.getGenerarBcnams062().getNumeroBoleta().toString());
			listaGenerarAbono.setNumeroRecap(c.getGenerarBcnams062().getNumeroRecap().toString());
			listaGenerarAbono.setNumeroVale(c.getGenerarBcnams062().getNumeroVale().toString());
			listaGenerarAbono.setFechaVale(c.getGenerarBcnams062().getFechaVale().toString());
			listaGenerarAbono.setCodigoAjuste(c.getGenerarBcnams062().getCodigoAjuste().toString());
			listaGenerarAbono.setMontoAbono(c.getGenerarBcnams062().getMontoAbono().toString());
			listaGenerarAbono.setValorTotalDiferido(c.getGenerarBcnams062().getValorTotalDiferido().toString());
			listaGenerarAbono.setSaldoPendienteFecha(c.getGenerarBcnams062().getSaldoPendienteFecha().toString());
			listaGenerarAbono.setValorCuota(c.getGenerarBcnams062().getValorCuota().toString());
			listaGenerarAbono.setNumeroCuotaPendiente(c.getGenerarBcnams062().getNumeroCuotaPendiente().toString());
			listaGenerarAbono.setNumeroTotalCuotas(c.getGenerarBcnams062().getNumeroTotalCuotas().toString());
			listaGenerarAbono.setCodigoMoneda(c.getGenerarBcnams062().getCodigoMoneda().toString());
			listaGenerarAbono.setTipoDiferido(c.getGenerarBcnams062().getTipoDiferido().toString());
			listaGenerarAbono.setCodigoUnico(c.getGenerarBcnams062().getCodigoUnico().toString());
			listaGenerarAbono.setSaldoPendiente(c.getGenerarBcnams062().getSaldoPendiente().toString());
			listaGenerarAbono.setSaldoPendienteAbono(c.getGenerarBcnams062().getSaldoPendienteAbono().toString());
			listaGenerarAbono.setValorCuotaAbono(c.getGenerarBcnams062().getValorCuotaAbono().toString());

			listaGeneraAbono.add(listaGenerarAbono);
		});

		return listaGeneraAbono;
	}

	// armarListaDiferidosPrecancelar
	private List<DiferidosAbonoGenerarEntrada> armarListaDiferidosAbono(RequestMs<DinBodyRequestGenerarAbono> entrada) {
		List<DiferidosAbonoGenerarEntrada> listaDiferidosAbono = new ArrayList<>();

		entrada.getDinBody().getListaDiferidosAbonar().stream().forEach(c -> {

			DiferidosAbonoGenerarEntrada diferidosAbonoEntrada = new DiferidosAbonoGenerarEntrada();

			diferidosAbonoEntrada.setNumeroTarjetaDiferido(
					new BigDecimal(desencriptarTarjeta(entrada, c.getNumeroTarjetaDiferido())));
			diferidosAbonoEntrada.setCodigoEstablecimiento(c.getCodigoEstablecimiento());
			diferidosAbonoEntrada.setNombreEstablecimiento(c.getNombreEstablecimiento());
			diferidosAbonoEntrada.setNumeroBoleta(new BigDecimal(c.getNumeroBoleta()));
			diferidosAbonoEntrada.setNumeroRecap(new BigDecimal(c.getNumeroRecap()));
			diferidosAbonoEntrada.setNumeroVale(new BigDecimal(c.getNumeroVale()));
			diferidosAbonoEntrada.setFechaVale(new BigDecimal(c.getFechaVale()));
			diferidosAbonoEntrada.setCodigoAjuste(new BigDecimal(c.getCodigoAjuste()));
			diferidosAbonoEntrada.setMontoAbono(new BigDecimal(c.getMontoAbono()));
			diferidosAbonoEntrada.setValorTotalDiferido(new BigDecimal(c.getValorTotalDiferido()));
			diferidosAbonoEntrada.setSaldoPendienteFecha(new BigDecimal(c.getSaldoPendienteFecha()));
			diferidosAbonoEntrada.setValorCuota(new BigDecimal(c.getValorCuota()));
			diferidosAbonoEntrada.setNumeroCuotaPendiente(new BigDecimal(c.getNumeroCuotaPendiente()));
			diferidosAbonoEntrada.setNumeroTotalCuotas(new BigDecimal(c.getNumeroTotalCuotas()));
			diferidosAbonoEntrada.setCodigoMoneda(new BigDecimal(c.getCodigoMoneda()));
			diferidosAbonoEntrada.setTipoDiferido(c.getTipoDiferido());
			diferidosAbonoEntrada.setCodigoUnico(new BigDecimal(c.getCodigoUnico()));
			diferidosAbonoEntrada.setSaldoPendiente(new BigDecimal(c.getSaldoPendiente()));
			diferidosAbonoEntrada.setSaldoPendienteAbono(new BigDecimal(c.getSaldoPendienteAbono()));
			diferidosAbonoEntrada.setValorCuotaAbono(new BigDecimal(c.getValorCuotaAbono()));

			listaDiferidosAbono.add(diferidosAbonoEntrada);

		});

		return completarListaDiferidosAbono(listaDiferidosAbono);

	}

	// completarListaDiferidosPrecancelar
	private List<DiferidosAbonoGenerarEntrada> completarListaDiferidosAbono(
			List<DiferidosAbonoGenerarEntrada> listaDiferidosAbono) {
		Integer tamanoListaDiferidosAbono = listaDiferidosAbono.size();

		List<DiferidosAbonoGenerarEntrada> listaVaciaDiferidosAbono = armarListaVaciaDiferidosAbono(
				tamanoListaDiferidosAbono, INDEXFIN);

		return Stream.concat(listaDiferidosAbono.stream(), listaVaciaDiferidosAbono.stream())
				.collect(Collectors.toList());
	}

	// armarListaVaciaDiferidosAbono
	private List<DiferidosAbonoGenerarEntrada> armarListaVaciaDiferidosAbono(Integer indexInicio, Integer indexFin) {
		List<DiferidosAbonoGenerarEntrada> listaDiferidosAbonoEntrada = new ArrayList<>();

		IntStream streams = IntStream.range(indexInicio, indexFin);

		streams.forEach(c -> {
			DiferidosAbonoGenerarEntrada diferidoAbonoEntrada = new DiferidosAbonoGenerarEntrada();
			diferidoAbonoEntrada.setNumeroTarjetaDiferido(new BigDecimal(0));
			diferidoAbonoEntrada.setCodigoEstablecimiento("");
			diferidoAbonoEntrada.setNombreEstablecimiento("");
			diferidoAbonoEntrada.setNumeroBoleta(new BigDecimal(0));
			diferidoAbonoEntrada.setNumeroRecap(new BigDecimal(0));
			diferidoAbonoEntrada.setNumeroVale(new BigDecimal(0));
			diferidoAbonoEntrada.setFechaVale(new BigDecimal(0));
			diferidoAbonoEntrada.setCodigoAjuste(new BigDecimal(0));
			diferidoAbonoEntrada.setMontoAbono(new BigDecimal(0));
			diferidoAbonoEntrada.setValorTotalDiferido(new BigDecimal(0));
			diferidoAbonoEntrada.setSaldoPendienteFecha(new BigDecimal(0));
			diferidoAbonoEntrada.setValorCuota(new BigDecimal(0));
			diferidoAbonoEntrada.setNumeroCuotaPendiente(new BigDecimal(0));
			diferidoAbonoEntrada.setNumeroTotalCuotas(new BigDecimal(0));
			diferidoAbonoEntrada.setCodigoMoneda(new BigDecimal(0));
			diferidoAbonoEntrada.setTipoDiferido("");
			diferidoAbonoEntrada.setCodigoUnico(new BigDecimal(0));
			diferidoAbonoEntrada.setSaldoPendiente(new BigDecimal(0));
			diferidoAbonoEntrada.setSaldoPendienteAbono(new BigDecimal(0));
			diferidoAbonoEntrada.setValorCuotaAbono(new BigDecimal(0));

			listaDiferidosAbonoEntrada.add(diferidoAbonoEntrada);
		});

		return listaDiferidosAbonoEntrada;

	}

	// obtenerDatosErrorResponse
	private ErrorMs obtenerDatosErrorResponse(ResponseAS400<DinBodyResponseGenerarBcnams062> salidaAS400Error) {
		ErrorMs dinError = new ErrorMs();
		dinError.setTipo(salidaAS400Error.getDinError().getTipo());
		dinError.setFecha(salidaAS400Error.getDinError().getFecha());
		dinError.setOrigen(salidaAS400Error.getDinError().getOrigen());
		dinError.setCodigo(salidaAS400Error.getDinBody().getBcnams062GenerarSalida().getCodigoTransaccion());
		dinError.setCodigoErrorProveedor(salidaAS400Error.getDinError().getCodigoErrorProveedor());
		dinError.setMensaje(salidaAS400Error.getDinBody().getBcnams062GenerarSalida().getDescripcionEstado());
		dinError.setDetalle(salidaAS400Error.getDinError().getDetalle());

		return dinError;
	}

	// generarRespuestaExitosa
	private ErrorMs generarRespuestaExitosa() {
		ErrorMs dinError = new ErrorMs();
		dinError.setTipo(TIPO_RESPUESTA_EXITOSA);
		dinError.setFecha(Instant.now().toString());
		dinError.setOrigen(ORIGEN_RESPUESTA_EXITOSA);
		dinError.setCodigo(CODIGO_RESPUESTA_EXITOSA);
		dinError.setCodigoErrorProveedor("");
		dinError.setMensaje(MENSAJE_RESPUESTA_EXITOSA);
		dinError.setDetalle(DETALLE_RESPUESTA_EXITOSA);

		return dinError;
	}

	// Desencriptar_Tarjeta
	private String desencriptarTarjeta(RequestMs<DinBodyRequestGenerarAbono> command, String numeroTarjeta) {

		String tarjeta = "";

		if (command.getDinHeader().getLlaveSimetrica().isEmpty() || command.getDinHeader().getLlaveSimetrica().isBlank()
				|| command.getDinHeader().getLlaveSimetrica() == null) {
			tarjeta = cifradoEntrada.decifrarDatos(numeroTarjeta);
		} else {
			tarjeta = cifradoEntrada.decifrarDatosV2(numeroTarjeta, command.getDinHeader().getCanalId(),
					command.getDinHeader().getAplicacionId(), command.getDinHeader().getLlaveSimetrica());
		}

		if (tarjeta.length() > 20 || tarjeta.length() == 0) {
			throw new MicroservicioError("9999", "Error al desencriptar tarjeta");
		}

		LOGGER.info("TARJETA: " + tarjeta);

		return tarjeta;

	}

	// Crear_Caso_PS
	public void crearCasoEnPeopleSoft(RequestMs<DinBodyRequestGenerarAbono> command) {

		DinBodyRequestCreaCasoPS bodyRequest = new DinBodyRequestCreaCasoPS();

		// Desencriptar_Tarjeta
		String numeroTarjetaEnclaro = "";
		numeroTarjetaEnclaro = desencriptarTarjeta(command, command.getDinBody().getNumeroTarjeta());

		// Variables
		String descripcionExitosa = "";
		String descripcion = "";
		String descripcionConcepto = "";
		String codigoTransaccion = "";
		String codigoAplicacion = "";

		// Codigo_Aplicacion
		if (command.getDinHeader().getCanalId().equals("MB")) {

			codigoAplicacion = "0041";
		}

		if (command.getDinHeader().getCanalId().equals("IN")) {

			codigoAplicacion = "0040";
		}

		// Procedencia_Fondos
		if (Objects.isNull(command.getDinBody().getDescripcionConcepto())) {

			descripcionConcepto = "";

		} else {

			descripcionConcepto = command.getDinBody().getDescripcionConcepto();

		}

		// Armar_Lista_Seleccionados
		if (command.getDinBody().getPagoBancoDiners().equals("true")) {

			descripcionExitosa = "El abono de sus diferidos se pago con exito, los diferidos seleccionados fueron: ";
			descripcion = descripcionExitosa + armarDiferidosSeleccionados(command) + " Procedencia de fondos: "
					+ descripcionConcepto;
			codigoTransaccion = "AMB";

		} else {

			descripcionExitosa = "Valor exigible del abono: " + command.getDinBody().getTotalAPagar()
					+ ", los diferidos seleccionados fueron: ";
			descripcion = descripcionExitosa + armarDiferidosSeleccionados(command) + " Procedencia de fondos: "
					+ descripcionConcepto;
			codigoTransaccion = "AIB";

		}

		bodyRequest.setNumeroDocumento(command.getDinBody().getNumeroIdentificacion());
		bodyRequest.setNumeroCuenta(" ");
		bodyRequest.setNumeroTarjeta(numeroTarjetaEnclaro);
		bodyRequest.setEstadoCaso("CERRA");
		bodyRequest.setCodigoTransaccion(codigoTransaccion);
		bodyRequest.setDescripcionMensaje(descripcion);
		bodyRequest.setCodigoAplicacion(codigoAplicacion);
		bodyRequest.setTipoDocumento(command.getDinBody().getTipoIdentificacion());
		bodyRequest.setTipoTransaccion("");

		var event = new RequestMs<>(command.getDinHeader(), bodyRequest);

		try {
			iCreacionCasosPSManager.publicar(event);
		} catch (Exception e) {
			throw new MicroservicioError(CODIGO_AS400_DEFAULT, "COLA", e.getMessage(), "");
		}
	}

	// Notificar_Abono
	public void notificacionAbono(RequestMs<DinBodyRequestGenerarAbono> command) {

		try {
			iNotificarAbonoManager.publicar(command);
		} catch (Exception e) {
			throw new MicroservicioError(CODIGO_AS400_DEFAULT, "COLA", e.getMessage(), "");
		}
	}

	// Armar Diferidos Seleccionados
	public String armarDiferidosSeleccionados(RequestMs<DinBodyRequestGenerarAbono> requestEntrada) {

		Integer i;
		String cadena = "";

		for (i = 0; i < requestEntrada.getDinBody().getListaDiferidosAbonar().size(); i++) {

			String numeroTarjetaEnmascarada = requestEntrada.getDinBody().getListaDiferidosAbonar().get(i)
					.getNumeroTarjetaEnmascarada();
			String codigoEstablecimiento = requestEntrada.getDinBody().getListaDiferidosAbonar().get(i)
					.getCodigoEstablecimiento();
			String montoAbono = requestEntrada.getDinBody().getListaDiferidosAbonar().get(i).getMontoAbono();
			String valorTotalDiferido = requestEntrada.getDinBody().getListaDiferidosAbonar().get(i)
					.getValorTotalDiferido();

			cadena = cadena + "/ " + "Numero de tarjeta: " + numeroTarjetaEnmascarada + " - "
					+ "Codigo de establecimiento: " + codigoEstablecimiento + " - " + "Monto del abono: " + montoAbono
					+ " - " + "Valor total del diferido: " + valorTotalDiferido;

		}

		return cadena;

	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/AsentarPagoTarjetasGrpcService.java`

**Size**: 7,656 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import ec.com.dinersclub.dddmodules.application.grpc.pago.BodyRequestPagoTarjeta;
import ec.com.dinersclub.dddmodules.application.grpc.pago.Header;
import ec.com.dinersclub.dddmodules.application.grpc.pago.PaginadoHeader;
import ec.com.dinersclub.dddmodules.application.grpc.pago.PagoTarjetaGrpc;
import ec.com.dinersclub.dddmodules.application.grpc.pago.PagoTarjetaRequest;
import ec.com.dinersclub.dddmodules.application.grpc.pago.PagoTarjetaRequest.Builder;
import ec.com.dinersclub.dddmodules.application.grpc.pago.PagoTarjetaResponse;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyResponseGenerarAbono;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.RequestBanredExt;
import ec.com.dinersclub.dto.ErrorMs;
import ec.com.dinersclub.dto.HeaderMs;
import ec.com.dinersclub.dto.PaginadoMs;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerGRPC;
import io.quarkus.grpc.GrpcClient;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import java.text.SimpleDateFormat;
import java.time.ZoneId;
import java.util.ArrayList;
import java.util.Date;
import java.util.TimeZone;

@ApplicationScoped
@DinLoggerGRPC
public class AsentarPagoTarjetasGrpcService {

	@Inject
	@GrpcClient("pagos-tarjetas")
	PagoTarjetaGrpc.PagoTarjetaBlockingStub PagoTarjeta;

	public ResponseMs<DinBodyResponseGenerarAbono> consultarValidacion(
			RequestMs<DinBodyRequestGenerarAbono> command, String bnk) throws AbstractMsExcepcion {

		Builder PagoTarjetaRequest = armarPagoTarjetaBuilder(command, bnk);
		PagoTarjetaRequest PagoTarjetaReq = PagoTarjetaRequest.build();

		try {

			PagoTarjetaResponse PagoTarjetaResponse = PagoTarjeta.consultarValidacion(PagoTarjetaReq);

			if (!PagoTarjetaResponse.getDinBody().getDescripcion().equals("")) {
				return armarRespuestaConsulta(PagoTarjetaResponse);
			} else {
				return new ResponseMs<>(this.obtenerHeaderMsDatosResponse(PagoTarjetaResponse),
						this.obtenerErrorDatosResponse(PagoTarjetaResponse));
			}

		} catch (AbstractMsExcepcion e) {

			return new ResponseMs<>(command.getDinHeader(), e.getDinError());

		} catch (Exception e) {

			return new ResponseMs<>(command.getDinHeader(), ExcepcionMs.procesar(e));
		}
	}

	private Builder armarPagoTarjetaBuilder(RequestMs<DinBodyRequestGenerarAbono> request, String bnk) {

		SimpleDateFormat sdf = new SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss.SSSz");
		sdf.setTimeZone(TimeZone.getTimeZone(ZoneId.of("America/Guayaquil")));
		String fechastr = sdf.format(new Date());

		String fecha = RequestBanredExt.obtenerFechaTarjeta((fechastr));

		Builder PagoTarjetaRequest = ec.com.dinersclub.dddmodules.application.grpc.pago.PagoTarjetaRequest.newBuilder();
		PagoTarjetaRequest.setDinHeader(armarHeaderRequest(request));
		PagoTarjetaRequest.setDinBody(BodyRequestPagoTarjeta.newBuilder()
						.setNumeroTarjeta(request.getDinBody().getNumeroTarjeta())
						.setFechaProcesamiento(fecha)
						.setFechaTransaccion(fecha)
						.setMontoTransaccion(request.getDinBody().getMontoTotalDebitarNoti())
						.setIdReferencia(bnk)
						.setIdComprobante(bnk)
						.setCuenta(request.getDinBody().getNumeroCuenta())
						.setTipoTransacion("AFE")
				.build());
		return PagoTarjetaRequest;
	}

	private Header armarHeaderRequest(RequestMs<DinBodyRequestGenerarAbono> command) {

		return Header.newBuilder()
				.setAplicacionId(this.validarStringNulos(command.getDinHeader().getAplicacionId()))
				.setCanalId(this.validarStringNulos(command.getDinHeader().getCanalId()))
				.setSesionId(this.validarStringNulos(command.getDinHeader().getSesionId()))
				.setDispositivo(this.validarStringNulos(command.getDinHeader().getDispositivo()))
				.setIdioma(this.validarStringNulos(command.getDinHeader().getIdioma()))
				.setPortalId(this.validarStringNulos(command.getDinHeader().getPortalId()))
				.setHoraTransaccion(this.validarStringNulos(command.getDinHeader().getHoraTransaccion()))
				.setIp(this.validarStringNulos(command.getDinHeader().getIp()))
				.setLlaveSimetrica(this.validarStringNulos(command.getDinHeader().getLlaveSimetrica()))
				.setUsuario(this.validarStringNulos(command.getDinHeader().getUsuario()))
				.setUuid(this.validarStringNulos(command.getDinHeader().getUuid()))
				.setPaginado(PaginadoHeader.newBuilder()
						.setCantRegistros(999999)
						.setNumPagActual(1)
						.setNumTotalPag(1).build())
				.build();
	}

	private ResponseMs<DinBodyResponseGenerarAbono> armarRespuestaConsulta(
			PagoTarjetaResponse PagoTarjetaResponse) {

		ResponseMs<DinBodyResponseGenerarAbono> responsePagoTarjeta = new ResponseMs<>(new HeaderMs());

		responsePagoTarjeta.setDinHeader(this.obtenerHeaderMsDatosResponse(PagoTarjetaResponse));

		DinBodyResponseGenerarAbono bodyResponsePagoTarjeta = new DinBodyResponseGenerarAbono();
		bodyResponsePagoTarjeta.setCodigoTransaccion(PagoTarjetaResponse.getDinBody().getCodigo());
		bodyResponsePagoTarjeta.setDescripcionEstado(PagoTarjetaResponse.getDinBody().getDescripcion());
		bodyResponsePagoTarjeta.setFecha("");
		bodyResponsePagoTarjeta.setHora("");
		bodyResponsePagoTarjeta.setListaDiferidosAbonar(new ArrayList<>());

		responsePagoTarjeta.setDinBody(bodyResponsePagoTarjeta);
		responsePagoTarjeta.setDinError(this.obtenerErrorDatosResponse(PagoTarjetaResponse));

		return responsePagoTarjeta;
	}

	private HeaderMs obtenerHeaderMsDatosResponse(PagoTarjetaResponse request) {

		HeaderMs dinHeader = new HeaderMs();
		dinHeader.setAplicacionId(request.getDinHeader().getAplicacionId());
		dinHeader.setCanalId(request.getDinHeader().getCanalId());
		dinHeader.setSesionId(request.getDinHeader().getSesionId());
		dinHeader.setDispositivo(request.getDinHeader().getDispositivo());
		dinHeader.setPortalId(request.getDinHeader().getPortalId());
		dinHeader.setIdioma(request.getDinHeader().getIdioma());
		dinHeader.setUuid(request.getDinHeader().getUuid());
		dinHeader.setIp(request.getDinHeader().getIp());
		dinHeader.setHoraTransaccion(request.getDinHeader().getHoraTransaccion());
		dinHeader.setLlaveSimetrica(request.getDinHeader().getLlaveSimetrica());
		dinHeader.setUsuario(request.getDinHeader().getUsuario());
		dinHeader.setPaginado(new PaginadoMs(request.getDinHeader().getPaginado().getCantRegistros(),
				request.getDinHeader().getPaginado().getNumTotalPag(),
				request.getDinHeader().getPaginado().getNumPagActual()));
		return dinHeader;

	}

	private ErrorMs obtenerErrorDatosResponse(PagoTarjetaResponse PagoTarjetaResponse) {

		ErrorMs dinError = new ErrorMs();

		dinError.setTipo(PagoTarjetaResponse.getDinError().getTipo());
		dinError.setFecha(PagoTarjetaResponse.getDinError().getFecha());
		dinError.setOrigen(this.validarStringNulos(PagoTarjetaResponse.getDinError().getOrigen()));

		dinError.setCodigo(this.validarStringNulos(PagoTarjetaResponse.getDinError().getCodigo()));

		dinError.setCodigoErrorProveedor(
				this.validarStringNulos(PagoTarjetaResponse.getDinError().getCodigoErrorProveedor()));

		dinError.setMensaje(this.validarStringNulos(PagoTarjetaResponse.getDinError().getMensaje()));

		dinError.setDetalle(this.validarStringNulos(PagoTarjetaResponse.getDinError().getDetalle()));

		return dinError;

	}

	private String validarStringNulos(String valor) {

		if (valor == null) {
			return "";
		}

		return valor.trim();
	}

}
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/CalcularAbonoServiceImpl.java`

**Size**: 1,017 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyRequestCalcularAbono;
import ec.com.dinersclub.dddmodules.domain.calcular.model.DinBodyResponseCalcularAbono;
import ec.com.dinersclub.dddmodules.domain.repository.ICalcularAbonoRepository;
import ec.com.dinersclub.dddmodules.infrastructure.repository.CalcularAbonoRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

@ApplicationScoped
public class CalcularAbonoServiceImpl implements ICalcularAbonoRepository {
	
	@Inject
	CalcularAbonoRepository calcularAbono;

	@Override
	public ResponseMs<DinBodyResponseCalcularAbono> calcularAbono(RequestMs<DinBodyRequestCalcularAbono> command)
			throws AbstractMsExcepcion, IllegalAccessException {

		return calcularAbono.calcularAbono(command);
		
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/ConsultarAbonoServiceImpl.java`

**Size**: 1,052 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyRequestConsultarAbono;
import ec.com.dinersclub.dddmodules.domain.consultar.model.DinBodyResponseConsultarAbono;
import ec.com.dinersclub.dddmodules.domain.repository.IConsultarAbonoRepository;
import ec.com.dinersclub.dddmodules.infrastructure.repository.ConsultarAbonoRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

@ApplicationScoped
public class ConsultarAbonoServiceImpl implements IConsultarAbonoRepository {
	
	@Inject
	ConsultarAbonoRepository consultarAbonoRepository;

	@Override
	public ResponseMs<DinBodyResponseConsultarAbono> consultarAbono(RequestMs<DinBodyRequestConsultarAbono> command)
			throws AbstractMsExcepcion, IllegalAccessException {

		return consultarAbonoRepository.consultarAbono(command);
		
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/GenerarAbonoServiceImpl.java`

**Size**: 1,000 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyResponseGenerarAbono;
import ec.com.dinersclub.dddmodules.domain.repository.IGenerarAbonoRepository;
import ec.com.dinersclub.dddmodules.infrastructure.repository.GenerarAbonoRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

@ApplicationScoped
public class GenerarAbonoServiceImpl implements IGenerarAbonoRepository {
	
	@Inject
	GenerarAbonoRepository generaAbono;

	@Override
	public ResponseMs<DinBodyResponseGenerarAbono> generarAbono(RequestMs<DinBodyRequestGenerarAbono> command)
			throws AbstractMsExcepcion, IllegalAccessException {

		return generaAbono.generarAbono(command);
		
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/TransferenciaFondosGrpcService.java`

**Size**: 10,457 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import org.eclipse.microprofile.faulttolerance.Timeout;

import ec.com.dinersclub.dddmodules.domain.generar.model.DinBodyRequestGenerarAbono;
import ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias.BodyRequestPagoTransferencia;
import ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias.Header;
import ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias.PaginadoHeader;
import ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias.PagoTransferenciaGrpc;
import ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias.PagoTransferenciaRequest;
import ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias.PagoTransferenciaRequest.Builder;
import ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias.PagoTransferenciaResponse;
import ec.com.dinersclub.dddmodules.infrastructure.transferencia.fondos.model.DinBodyResponseTransferenciaFondos;
import ec.com.dinersclub.dddmodules.infrastructure.transferencia.fondos.model.ListaCostos;
import ec.com.dinersclub.dto.ErrorMs;
import ec.com.dinersclub.dto.HeaderMs;
import ec.com.dinersclub.dto.PaginadoMs;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerGRPC;
import io.quarkus.grpc.GrpcClient;

@ApplicationScoped
@DinLoggerGRPC
@Timeout(25000)
public class TransferenciaFondosGrpcService {
	
	@Inject
	@GrpcClient("transferencia-fondos")
	PagoTransferenciaGrpc.PagoTransferenciaBlockingStub PagoTransferencia;

	public ResponseMs<DinBodyResponseTransferenciaFondos> pagoTransferencia(
			RequestMs<DinBodyRequestGenerarAbono> command) throws AbstractMsExcepcion {

		PagoTransferenciaRequest.Builder PagoTransferenciaRequest = armarPagoTransferenciaBuilder(command);
		PagoTransferenciaRequest PagoTransferenciaReq = PagoTransferenciaRequest.build();

		try {

			PagoTransferenciaResponse PagoTransferenciaResponse = PagoTransferencia
					.pagoTransferencia(PagoTransferenciaReq);

			if (!PagoTransferenciaResponse.getDinBody().getCodTransaccion().equals("")) {
				command.getDinBody().setPi(PagoTransferenciaResponse.getDinBody().getReferencia());
				return armarRespuestaConsulta(PagoTransferenciaResponse, command);
			} else {
				return new ResponseMs<>(this.obtenerHeaderMsDatosResponse(PagoTransferenciaResponse),
						this.obtenerErrorDatosResponse(PagoTransferenciaResponse));
			}

		} catch (AbstractMsExcepcion e) {

			return new ResponseMs<>(command.getDinHeader(), e.getDinError());

		} catch (Exception e) {

			return new ResponseMs<>(command.getDinHeader(), ExcepcionMs.procesar(e));
		}
	}

	private Builder armarPagoTransferenciaBuilder(RequestMs<DinBodyRequestGenerarAbono> request) {
		PagoTransferenciaRequest.Builder PagoTransferenciaRequest = ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias.PagoTransferenciaRequest.newBuilder();
		PagoTransferenciaRequest.setDinHeader(armarHeaderRequest(request));
		PagoTransferenciaRequest.setDinBody(BodyRequestPagoTransferencia.newBuilder()
						.setModo("AFE")
						.setProducto("TCDIN")
						.setTipoProducto("TCD")
						.setNumCuentaCliente(request.getDinBody().getNumeroCuenta())
						.setTipoCuentaCliente(request.getDinBody().getTipoCuenta()) //Solicitado a Technisys
						.setNombreCliente(request.getDinBody().getNombreCliente()) //Solicitado a Technisys
						.setIdCliente(request.getDinBody().getNumeroIdentificacion())
						.setCiudadCliente("QUITO")
						.setMonto(request.getDinBody().getTotalAPagar())
						.setMoneda("36")
						.setCuentaTarjetaBeneficiario(request.getDinBody().getNumeroTarjeta())
						.setTipoCuentaBeneficiario("TA")
						.setIdBeneficiario(request.getDinBody().getNumeroIdentificacion())
						.setNombreBeneficiario(request.getDinBody().getNombreCliente())
						.setTelefonoMovilBeneficiario("") 
						.setCodigoBancoBeneficiario(request.getDinBody().getCodigoBanco()) //Solicitado a Technisys
						.setCodigoBancoBeneficiarioFI("")
						.setCodigoBancoBeneficiarioABA("")
						.setTipoTransaccion("TAR")
						.setCodEntidad(request.getDinBody().getEntidad())
						.setCodMarca(request.getDinBody().getMarca())
						.setCorreo("")
						.setDescripcionMotivo("Pago Abono")
						.setCodConcepto("18")
				.build());
		return PagoTransferenciaRequest;
	}

	private Header armarHeaderRequest(RequestMs<DinBodyRequestGenerarAbono> command) {

		return Header.newBuilder()
				.setAplicacionId(this.validarStringNulos(command.getDinHeader().getAplicacionId()))
				.setCanalId(this.validarStringNulos(command.getDinHeader().getCanalId()))
				.setSesionId(this.validarStringNulos(command.getDinHeader().getSesionId()))
				.setDispositivo(this.validarStringNulos(command.getDinHeader().getDispositivo()))
				.setIdioma(this.validarStringNulos(command.getDinHeader().getIdioma()))
				.setPortalId(this.validarStringNulos(command.getDinHeader().getPortalId()))
				.setHoraTransaccion(this.validarStringNulos(command.getDinHeader().getHoraTransaccion()))
				.setIp(this.validarStringNulos(command.getDinHeader().getIp()))
				.setLlaveSimetrica(this.validarStringNulos(command.getDinHeader().getLlaveSimetrica()))
				.setUsuario(this.validarStringNulos(command.getDinHeader().getUsuario()))
				.setUuid(this.validarStringNulos(command.getDinHeader().getUuid()))
				.setPaginado(PaginadoHeader.newBuilder()
						.setCantRegistros(999999)
						.setNumPagActual(1)
						.setNumTotalPag(1).build())
				.build();
	}

	private ResponseMs<DinBodyResponseTransferenciaFondos> armarRespuestaConsulta(
			PagoTransferenciaResponse PagoTransferenciaResponse, RequestMs<DinBodyRequestGenerarAbono> command) {

		ResponseMs<DinBodyResponseTransferenciaFondos> responsePagoTransferencia = new ResponseMs<>(new HeaderMs());

		responsePagoTransferencia.setDinHeader(this.obtenerHeaderMsDatosResponse(PagoTransferenciaResponse));

		DinBodyResponseTransferenciaFondos bodyResponsePagoTransferencia = new DinBodyResponseTransferenciaFondos();
		bodyResponsePagoTransferencia.setCodTransaccion(PagoTransferenciaResponse.getDinBody().getCodTransaccion());
		bodyResponsePagoTransferencia.setDescripcionEstado(PagoTransferenciaResponse.getDinBody().getDescripcionEstado());
		bodyResponsePagoTransferencia.setNombreBeneficiario(PagoTransferenciaResponse.getDinBody().getNombreBeneficiario());
		bodyResponsePagoTransferencia.setIdBeneficiario(PagoTransferenciaResponse.getDinBody().getIdBeneficiario());
		bodyResponsePagoTransferencia.setFechaProceso(PagoTransferenciaResponse.getDinBody().getFechaProceso());
		bodyResponsePagoTransferencia.setFechaYHoraTransaccion(PagoTransferenciaResponse.getDinBody().getFechaYHoraTransaccion());
		bodyResponsePagoTransferencia.setReferencia(PagoTransferenciaResponse.getDinBody().getReferencia());
		bodyResponsePagoTransferencia.setCodTransaccion(PagoTransferenciaResponse.getDinBody().getCodTransaccion());
		bodyResponsePagoTransferencia.setListaCostos(this.obtenerCostos(PagoTransferenciaResponse));

		responsePagoTransferencia.setDinBody(bodyResponsePagoTransferencia);
		responsePagoTransferencia.setDinError(this.obtenerErrorDatosResponse(PagoTransferenciaResponse));

		command.getDinBody().setMontoTotalDebitarNoti(PagoTransferenciaResponse.getDinBody().getMontoTotalDebitadoNoti());
		return responsePagoTransferencia;
	}

	private List<ec.com.dinersclub.dddmodules.infrastructure.transferencia.fondos.model.ListaCostos> obtenerCostos(PagoTransferenciaResponse response) {

		if (response.getDinBody().getListaCostosList().isEmpty()) {
			return new ArrayList<>();
		} else {
			return response.getDinBody().getListaCostosList().stream()
					.map(m -> {
						ec.com.dinersclub.dddmodules.infrastructure.transferencia.fondos.model.ListaCostos costo = new ListaCostos();
						costo.setValor(m.getValor());
						costo.setTipo(m.getTipo());
						costo.setDescripcion(m.getDescripcion());
						costo.setMoneda(m.getMoneda());
						costo.setValor(m.getValor());
						costo.setValorAcCcy(m.getValorAcCcy());
						return costo;
					})
					.collect(Collectors.toList());
		}

	}

	private HeaderMs obtenerHeaderMsDatosResponse(PagoTransferenciaResponse request) {

		HeaderMs dinHeader = new HeaderMs();
		dinHeader.setAplicacionId(request.getDinHeader().getAplicacionId());
		dinHeader.setCanalId(request.getDinHeader().getCanalId());
		dinHeader.setSesionId(request.getDinHeader().getSesionId());
		dinHeader.setDispositivo(request.getDinHeader().getDispositivo());
		dinHeader.setPortalId(request.getDinHeader().getPortalId());
		dinHeader.setIdioma(request.getDinHeader().getIdioma());
		dinHeader.setUuid(request.getDinHeader().getUuid());
		dinHeader.setIp(request.getDinHeader().getIp());
		dinHeader.setHoraTransaccion(request.getDinHeader().getHoraTransaccion());
		dinHeader.setLlaveSimetrica(request.getDinHeader().getLlaveSimetrica());
		dinHeader.setUsuario(request.getDinHeader().getUsuario());
		dinHeader.setPaginado(new PaginadoMs(request.getDinHeader().getPaginado().getCantRegistros(),
				request.getDinHeader().getPaginado().getNumTotalPag(),
				request.getDinHeader().getPaginado().getNumPagActual()));
		return dinHeader;

	}

	private ErrorMs obtenerErrorDatosResponse(PagoTransferenciaResponse PagoTransferenciaResponse) {

		ErrorMs dinError = new ErrorMs();

		dinError.setTipo(PagoTransferenciaResponse.getDinError().getTipo());
		dinError.setFecha(PagoTransferenciaResponse.getDinError().getFecha());
		dinError.setOrigen(this.validarStringNulos(PagoTransferenciaResponse.getDinError().getOrigen()));

		dinError.setCodigo(this.validarStringNulos(PagoTransferenciaResponse.getDinError().getCodigo()));

		dinError.setCodigoErrorProveedor(
				this.validarStringNulos(PagoTransferenciaResponse.getDinError().getCodigoErrorProveedor()));

		dinError.setMensaje(this.validarStringNulos(PagoTransferenciaResponse.getDinError().getMensaje()));

		dinError.setDetalle(this.validarStringNulos(PagoTransferenciaResponse.getDinError().getDetalle()));

		return dinError;

	}

	private String validarStringNulos(String valor) {

		if (valor == null) {
			return "";
		}

		return valor.trim();
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/proto/pago.proto`

**Size**: 1,544 characters

```text
syntax = "proto3";

option java_multiple_files = true;
option java_package = "ec.com.dinersclub.dddmodules.application.grpc.pago";
option java_outer_classname = "PagoTarjetaProto";

package pago;

service PagoTarjeta {
    rpc consultarValidacion (PagoTarjetaRequest) returns (PagoTarjetaResponse) {}
}

message PagoTarjetaRequest {
    Header dinHeader = 1;
    BodyRequestPagoTarjeta dinBody = 2;
}

message Header {
	string aplicacionId = 1;
	string canalId = 2;
	string sesionId = 3;
	string dispositivo = 4;
	string idioma = 5;
	string portalId = 6;
	string uuid = 7;
	string ip = 8;
	string horaTransaccion = 9;
	string llaveSimetrica = 10;
	string usuario = 11;
	PaginadoHeader paginado = 12;
	repeated TagsHeader tags = 13;
}

message PaginadoHeader {
    int32 cantRegistros = 1;
	int32 numTotalPag = 2;
	int32 numPagActual = 3;
}

message TagsHeader {
    string clave = 1;
	string valor = 2;
}

message BodyRequestPagoTarjeta {
    string numeroTarjeta = 1;
		string fechaProcesamiento = 2;
		string fechaTransaccion = 3;
		string montoTransaccion = 4;
		string idReferencia = 5;
		string idComprobante = 6;
		string cuenta = 7;
		string tipoTransacion = 8;
}

message PagoTarjetaResponse {
	Header dinHeader = 1;
	BodyResponsePagoTarjeta dinBody = 2;
	Error dinError = 3;
}

message BodyResponsePagoTarjeta {
	 string codigo = 1;
	 string descripcion = 2;
}

message Error {
	string tipo = 1;
	string fecha = 2;
	string origen = 3;
	string codigo = 4;
	string codigoErrorProveedor = 5;
	string mensaje = 6;
	string detalle = 7;
}



```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/proto/transferencias.proto`

**Size**: 2,474 characters

```text
syntax = "proto3";

option java_multiple_files = true;
option java_package = "ec.com.dinersclub.dddmodules.infrastructure.grpc.transferencias";
option java_outer_classname = "PagoTransferenciaProto";

package transferencias;

service PagoTransferencia {
    rpc pagoTransferencia (PagoTransferenciaRequest) returns (PagoTransferenciaResponse) {}
}

message PagoTransferenciaRequest {
    Header dinHeader = 1;
    BodyRequestPagoTransferencia dinBody = 2;
}

message Header {
	string aplicacionId = 1;
	string canalId = 2;
	string sesionId = 3;
	string dispositivo = 4;
	string idioma = 5;
	string portalId = 6;
	string uuid = 7;
	string ip = 8;
	string horaTransaccion = 9;
	string llaveSimetrica = 10;
	string usuario = 11;
	PaginadoHeader paginado = 12;
	repeated TagsHeader tags = 13;
}

message PaginadoHeader {
    int32 cantRegistros = 1;
	int32 numTotalPag = 2;
	int32 numPagActual = 3;
}

message TagsHeader {
    string clave = 1;
	string valor = 2;
}

message Error {
	string tipo = 1;
	string fecha = 2;
	string origen = 3;
	string codigo = 4;
	string codigoErrorProveedor = 5;
	string mensaje = 6;
	string detalle = 7;
}

message BodyRequestPagoTransferencia {
	string modo = 1;
	string producto = 2;
	string tipoProducto = 3;
	string numCuentaCliente = 4;
	string tipoCuentaCliente = 5;
	string nombreCliente = 6;
	string idCliente = 7;
	string ciudadCliente = 8;
	string monto = 9;
	string moneda = 10;
	string cuentaTarjetaBeneficiario = 11;
	string tipoCuentaBeneficiario = 12;
	string idBeneficiario = 13;
	string nombreBeneficiario = 14;
	string telefonoMovilBeneficiario = 15;
	string codigoBancoBeneficiario = 16;
	string codigoBancoBeneficiarioFI = 17;
	string codigoBancoBeneficiarioABA = 18;
	string tipoTransaccion = 19;
	string codEntidad = 20;
	string codMarca = 21;
	string correo = 22;
	string descripcionMotivo = 23;
	string codConcepto = 24;
}

message PagoTransferenciaResponse {
	Header dinHeader = 1;
	BodyResponsePagoTransferencia dinBody = 2;
	Error dinError = 3;
}

message BodyResponsePagoTransferencia {
	string codTransaccion = 1;
	string descripcionEstado = 2;
	string nombreBeneficiario = 3;
	string idBeneficiario = 4;
	string fechaProceso = 5;
	string fechaYHoraTransaccion = 6;
	string referencia = 7;
	string pi = 8;
	string montoTotalDebitadoNoti = 9;
	repeated ListaCostos listaCostos = 10;
}

message ListaCostos {
    string tipo = 1;
	string descripcion = 2;
	string moneda = 3;
	string valor = 4;
	string valorAcCcy = 5;
}
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/resources/META-INF/microprofile-config-dev.properties`

**Size**: 3,329 characters

```text
# Configuración para llamar servicio del conector AS400 GESTOR
conectorAs400-gestor/mp-rest/url=${AS_400_URL}
conectorAs400-gestor/mp-rest/connectTimeout=${AS_400_TIMEOUT}
conectorAs400-gestor/mp-rest/scope=javax.inject.Singleton
conectorAs400-gestor/mp-rest/hostnameVerifier=io.quarkus.restclient.NoopHostnameVerifier

#Permite confiar en certificados autofirmados
quarkus.tls.trust-all=true

# Configures the Time Zone
quarkus.http.time-zone=${TZ:America/Guayaquil}
quarkus.native.additional-build-args=-Duser.timezone=${TZ:America/Guayaquil}

llaves.criptograficas.canal.url=${CRIPTOGRAFIA_CANAL_PATH}
llaves.criptograficas.aplicacion.canal.url=${CRIPTOGRAFIA_APLICACION_CANAL_PATH}

llaves.simetrica.tamanio=${LLAVES_SIMETRICA_TAMANIO}

# Configuración de seguridad ssl en nativo.
quarkus.ssl.native=true

# Configures the AMQP broker credentials, AMQP assigned port number is 5672 or 5671 for AMQPS (TLS/SSL encrypted AMQP).
amqp-host=${MQ_HOST}
amqp-port=${MQ_PORT}
amqp-username=${MQ_USER}
amqp-password=${MQ_PASSWORD}

#Configuracion the gRPC client msl-pro-pag-transferencias-pagos
quarkus.grpc.clients.transferencia-fondos.host=${MSL_TRANSFERENCIA_FONDOS}
quarkus.grpc.clients.transferencia-fondos.port=9000
quarkus.grpc.server.enable-reflection-service=true

# Configuracion the gRPC client msl-pro-pag-transfer-tarjetas
quarkus.grpc.clients.pagos-tarjetas.host=${MSL_TRANSFERENCIA_TARJETAS}
quarkus.grpc.clients.pagos-tarjetas.port=9000

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola para LOGS)
mp.messaging.outgoing.audit-out.connector=smallrye-amqp
mp.messaging.outgoing.audit-out.address=audit

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola para crear caso en PS)
mp.messaging.outgoing.crm-casos-crear-out.connector=smallrye-amqp
mp.messaging.outgoing.crm-casos-crear-out.address=crm.casos.crear

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola notificar precancelacion)
mp.messaging.outgoing.notificacion-abonos-out.connector=smallrye-amqp
mp.messaging.outgoing.notificacion-abonos-out.address=notificacion.abonos

# Configuring the Flag (Poner habilitar la cola para LOGS), se debe crear el config map para esta variable de entorno con el nombre del microservicio.
# Cambiar en el template.yaml
quarkus.reactive-messaging.health.enabled=${FLAG_HEALTH_CHECK:false}

# Configuración para llamar conector AS400 con el programa BCNAMS061.
as400.bcnams062.hostname=${AS400_BCNAMS062_HOSTNAME}
as400.bcnams062.moduloRPG=${AS400_BCNAMS062_MODULO_RPG}
as400.bcnams062.programa.consultar=${AS400_BCNAMS062_PROGRAMA_CONSULTA}
as400.bcnams062.programa.grabar=${AS400_BCNAMS062_PROGRAMA_GRABAR}
as400.bcnams062.libraryList=${AS400_BCNAMS062_LIBRARY_LIST}
as400.bcnams062.rutaPath=${AS400_BCNAMS062_RUTA_PATH}
as400.bcnams062.comandoRPG=${AS400_BCNAMS062_COMANDO_RPG}
as400.bcnams062.longitudSalida.consultar=${AS400_BCNAMS062_LONGITUD_SALIDA_CONSULTAR}
as400.bcnams062.longitudSalida.grabar=${AS400_BCNAMS062_LONGITUD_SALIDA_GRABAR}
as400.bcnams062.limpiarCache=${AS400_BCNAMS062_LIMPIAR_CACHE}

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola Reverso T24)
mp.messaging.outgoing.reverso-t24-pago-out.connector=smallrye-amqp
mp.messaging.outgoing.reverso-t24-pago-out.address=reverso.t24.transfer

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/resources/META-INF/microprofile-config-test.properties`

**Size**: 2,183 characters

```text
# Configuración para llamar servicio del conector AS400 GESTOR
conectorAs400-gestor/mp-rest/url=https://msc-conector-as400-gestor-cal-dinersclub-migracion-cal.apps.din-ros-can-dev.9gqx.p1.openshiftapps.com/api
conectorAs400-gestor/mp-rest/connectTimeout=60000
conectorAs400-gestor/mp-rest/scope=javax.inject.Singleton
conectorAs400-gestor/mp-rest/hostnameVerifier=io.quarkus.restclient.NoopHostnameVerifier
quarkus.tls.trust-all=true


quarkus.tls.trust-all=true
quarkus.ssl.native=true

# Configuración para llamar conector AS400 con el programa AFCRM117.
as400.bcnams062.comandoRPG=LIBDCDN
as400.bcnams062.hostname=myISeries
as400.bcnams062.libraryList=LIBOBJ,DVMCOMUN,QGPL
as400.bcnams062.limpiarCache=0
as400.bcnams062.moduloRPG=BCNAMS062
as400.bcnams062.rutaPath=/QSYS.LIB/LIBOBJ.LIB/BCNAMS062.SRVPGM
as400.bcnams062.programa.consulta=PrConsultaDifAbonar
as400.bcnams062.programa.abono=PrTotalDifAbonar


llaves.criptograficas.canal.url=${CRIPTOGRAFIA_CANAL_PATH}
llaves.criptograficas.aplicacion.canal.url=${CRIPTOGRAFIA_APLICACION_CANAL_PATH}
llaves.simetrica.tamanio=${LLAVES_SIMETRICA_TAMANIO}

# Configures the AMQP broker credentials, AMQP assigned port number is 5672 or 5671 for AMQPS (TLS/SSL encrypted AMQP).
amqp-host=localhost
amqp-port=5672
amqp-username=admin
amqp-password=admin

quarkus.reactive-messaging.health.enabled=false

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola para LOGS)
mp.messaging.outgoing.audit-out.connector=smallrye-amqp
mp.messaging.outgoing.audit-out.address=audit

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola notificar precancelacion)
mp.messaging.outgoing.notificacion-abonos-out.connector=smallrye-amqp
mp.messaging.outgoing.notificacion-abonos-out.address=notificacion.abonos

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola Reverso T24)
mp.messaging.outgoing.reverso-t24-pago-out.connector=smallrye-amqp
mp.messaging.outgoing.reverso-t24-pago-out.address=reverso.t24.transfer

# Configuracion the gRPC client msl-pro-pag-transfer-tarjetas
quarkus.grpc.clients.pagos-tarjetas.host=localhost
quarkus.grpc.clients.pagos-tarjetas.port=9000

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/resources/commons-logging.properties`

**Size**: 159 characters

```text
org.apache.commons.logging.Log=org.apache.commons.logging.impl.Log4JLogger
org.apache.commons.logging.LogFactory=org.apache.commons.logging.impl.LogFactoryImpl
```

---

File ends here
File starts here
### 📝 `openshift/configmap.cal.yaml`

**Size**: 848 characters

```yaml
kind: ConfigMap
apiVersion: v1
metadata:
  name: msd-pro-tar-dc-abonos-diferidos
  namespace: dinersclub-migracion-cal
data:
  flag.healthcheck: 'false'
  llave.simetrica.tamanio: '192'
  timezonems: 'America/Guayaquil'
  usuarios: 'USERCAL'
  as400.bcnams062.hostname: myISeries
  as400.bcnams062.moduloRPG: BCNAMS062
  as400.bcnams062.programa.consultar: PrConsultaDifAbonar
  as400.bcnams062.programa.grabar: PrGrabaDifAbonar
  as400.bcnams062.libraryList: 'LIBOBJ,DVMCOMUN,QGPL'
  as400.bcnams062.rutaPath: /QSYS.LIB/LIBOBJ.LIB/BCNAMS062.SRVPGM
  as400.bcnams062.comandoRPG: LIBDCDN
  as400.bcnams062.longitudSalida.consultar: '4975'
  as400.bcnams062.longitudSalida.grabar: '3113'
  as400.bcnams062.limpiarCache: '0'
  msl.tranferencia.fondos: msl-pro-pag-transferencias-pagos-cal
  msl.tranferencia.tarjetas: msl-pro-pag-transfer-tarjetas-cal
```

---

File ends here
File starts here
### 📝 `openshift/configmap.dev.yaml`

**Size**: 847 characters

```yaml
kind: ConfigMap
apiVersion: v1
metadata:
  name: msd-pro-tar-dc-abonos-diferidos
  namespace: dinersclub-migracion-dev
data:
  flag.healthcheck: 'false'
  llave.simetrica.tamanio: '192'
  timezonems: 'America/Guayaquil'
  usuarios: 'USERCU'
  as400.bcnams062.hostname: myISeries
  as400.bcnams062.moduloRPG: BCNAMS062
  as400.bcnams062.programa.consultar: PrConsultaDifAbonar
  as400.bcnams062.programa.grabar: PrGrabaDifAbonar
  as400.bcnams062.libraryList: 'LIBOBJ,DVMCOMUN,QGPL'
  as400.bcnams062.rutaPath: /QSYS.LIB/LIBOBJ.LIB/BCNAMS062.SRVPGM
  as400.bcnams062.comandoRPG: LIBDCDN
  as400.bcnams062.longitudSalida.consultar: '4975'
  as400.bcnams062.longitudSalida.grabar: '3113'
  as400.bcnams062.limpiarCache: '0'
  msl.tranferencia.fondos: msl-pro-pag-transferencias-pagos-dev
  msl.tranferencia.tarjetas: msl-pro-pag-transfer-tarjetas-dev
```

---

File ends here
File starts here
### 📝 `openshift/configmap.gsf.yaml`

**Size**: 848 characters

```yaml
kind: ConfigMap
apiVersion: v1
metadata:
  name: msd-pro-tar-dc-abonos-diferidos
  namespace: dinersclub-migracion-gsf
data:
  flag.healthcheck: 'false'
  llave.simetrica.tamanio: '192'
  timezonems: 'America/Guayaquil'
  usuarios: 'USERCAL'
  as400.bcnams062.hostname: myISeries
  as400.bcnams062.moduloRPG: BCNAMS062
  as400.bcnams062.programa.consultar: PrConsultaDifAbonar
  as400.bcnams062.programa.grabar: PrGrabaDifAbonar
  as400.bcnams062.libraryList: 'LIBOBJ,DVMCOMUN,QGPL'
  as400.bcnams062.rutaPath: /QSYS.LIB/LIBOBJ.LIB/BCNAMS062.SRVPGM
  as400.bcnams062.comandoRPG: LIBDCDN
  as400.bcnams062.longitudSalida.consultar: '4975'
  as400.bcnams062.longitudSalida.grabar: '3113'
  as400.bcnams062.limpiarCache: '0'
  msl.tranferencia.fondos: msl-pro-pag-transferencias-pagos-gsf
  msl.tranferencia.tarjetas: msl-pro-pag-transfer-tarjetas-gsf
```

---

File ends here
File starts here
### 📝 `openshift/configmap.prod.yaml`

**Size**: 844 characters

```yaml
kind: ConfigMap
apiVersion: v1
metadata:
  name: msd-pro-tar-dc-abonos-diferidos
  namespace: din-microservicios
data:
  flag.healthcheck: 'false'
  llave.simetrica.tamanio: '192'
  timezonems: 'America/Guayaquil'
  usuarios: 'USERCAL'
  as400.bcnams062.hostname: myISeries
  as400.bcnams062.moduloRPG: BCNAMS062
  as400.bcnams062.programa.consultar: PrConsultaDifAbonar
  as400.bcnams062.programa.grabar: PrGrabaDifAbonar
  as400.bcnams062.libraryList: 'LIBOBJ,DVMCOMUN,QGPL'
  as400.bcnams062.rutaPath: /QSYS.LIB/LIBOBJ.LIB/BCNAMS062.SRVPGM
  as400.bcnams062.comandoRPG: LIBDCDN
  as400.bcnams062.longitudSalida.consultar: '4975'
  as400.bcnams062.longitudSalida.grabar: '3113'
  as400.bcnams062.limpiarCache: '0'
  msl.tranferencia.fondos: msl-pro-pag-transferencias-pagos-prod
  msl.tranferencia.tarjetas: msl-pro-pag-transfer-tarjetas-prod
```

---

File ends here
File starts here
### 📝 `openshift/template-prod.yaml`

**Size**: 6,462 characters

```yaml
apiVersion: template.openshift.io/v1
kind: Template
metadata:
  annotations:
    description: OpenShift template
    tags: "instant-${APP_NAME},${APP_NAME}"
  name: ${APP_NAME}
objects:
  - apiVersion: v1
    kind: Service
    metadata:
      labels:
        app: ${APP_NAME}
      name: ${APP_NAME}
    spec:
      ports:
        - name: "${APP_NAME}-http"
          port: 8080
          protocol: TCP
          targetPort: 8080
        - name: "${APP_NAME}-grpc"
          port: 9000
          protocol: TCP
          targetPort: 9000
      selector:
        app: ${APP_NAME}
        deploymentconfig: ${APP_NAME}
      sessionAffinity: None
      type: ClusterIP
  - apiVersion: v1
    kind: Route
    metadata:
      annotations:
        description: Route http service.
      labels:
        app: ${APP_NAME}
      name: ${APP_NAME}
    spec:
      port:
        targetPort: "${APP_NAME}-http"
      tls:
        termination: edge
      to:
        kind: Service
        name: ${APP_NAME}
  - apiVersion: v1
    kind: DeploymentConfig
    metadata:
      labels:
        app: ${APP_NAME}
        deploymentconfig: ${APP_NAME}
      name: ${APP_NAME}
    spec:
      replicas: 2
      selector:
        app: ${APP_NAME}
        deploymentconfig: ${APP_NAME}
      strategy:
        resources: {}
        rollingParams:
          intervalSeconds: 1
          maxSurge: 25%
          maxUnavailable: 0
          timeoutSeconds: 600
          updatePeriodSeconds: 1
        type: Rolling
      template:
        metadata:
          creationTimestamp: null
          labels:
            app: ${APP_NAME}
            deploymentconfig: ${APP_NAME}
          annotations:
            sidecar.istio.io/inject: "true"
        spec:
          serviceAccountName: ${SERVICE_ACCOUNT}
          imagePullSecrets:
            - name: ${PULL_SECRET}
          containers:
            - env:
                - name: APP_NAME
                  value: "${APP_NAME}"
                - name: APP_VERSION
                  value: "${APP_VERSION}"
                - name: AMBIENTE
                  value: "${AMBIENTE}"
                - name: AS_400_URL
                  valueFrom:
                   configMapKeyRef:
                    name: configuraciones-microservicios-conectores
                    key: conector.as400.gestor.url
                - name: AS_400_SCOPE
                  valueFrom:
                   configMapKeyRef:
                    name: configuraciones-microservicios-conectores
                    key: conector.as400.gestor.scope
                - name: AS_400_TIMEOUT
                  valueFrom:
                   configMapKeyRef:
                    name: configuraciones-microservicios-conectores
                    key: conector.as400.gestor.timeout
                - name: MQ_HOST
                  valueFrom:
                   secretKeyRef:
                    name: activemq
                    key: host
                - name: MQ_USER
                  valueFrom:
                   secretKeyRef:
                    name: activemq
                    key: usuario
                - name: MQ_PASSWORD
                  valueFrom:
                   secretKeyRef:
                    name: activemq
                    key: clave
                - name: MQ_PORT
                  valueFrom:
                   secretKeyRef:
                    name: activemq
                    key: puerto
                - name: PATH_LOGS_MS_CONTINGENCIA
                  valueFrom:
                   configMapKeyRef:
                    name: configuracion-logs
                    key: microservicios.path.logs
                - name: FLAG_HEALTH_CHECK
                  valueFrom:
                   configMapKeyRef:
                    name: msd-pro-tar-dc-abonos-diferidos
                    key: flag.healthcheck
                - name: USUARIOS_CONF
                  valueFrom:
                    configMapKeyRef:
                      name: msd-pro-tar-dc-abonos-diferidos
                      key: usuarios
                - name: OTEL_EXPORTER_OTLP_ENDPOINT
                  valueFrom:
                   configMapKeyRef:
                    name: opentelemetry
                    key: host
                - name: OTEL_NAMESPACE
                  valueFrom:
                   configMapKeyRef:
                    name: opentelemetry
                    key: namespace
              image: "${REGISTRY}"
              imagePullPolicy: Always
              name: ${APP_NAME}
              ports:
                - containerPort: 8080
                  protocol: TCP
                - containerPort: 9000
                  protocol: TCP
              livenessProbe:
                failureThreshold: 3
                httpGet:
                  path: q/health/live
                  port: 8080
                initialDelaySeconds: 60
                periodSeconds: 20
                successThreshold: 1
                timeoutSeconds: 5
              readinessProbe:
                failureThreshold: 3
                httpGet:
                  path: q/health/ready
                  port: 8080
                initialDelaySeconds: 60
                periodSeconds: 20
                successThreshold: 1
                timeoutSeconds: 5
              volumeMounts:
                - mountPath: "/var/opt/logs-ms/"
                  name: path-microservicio-logs 
              resources:
                limits:
                  cpu: 250m
                  memory: 256Mi
                requests:
                  cpu: 150m
                  memory: 128Mi
              terminationMessagePath: /dev/termination-log
          dnsPolicy: ClusterFirst
          volumes:
            - name: path-microservicio-logs
              emptyDir: {}                    
          restartPolicy: Always
          securityContext: {}
          terminationGracePeriodSeconds: 30
      triggers:
      - type: ConfigChange
parameters:
  - displayName: App name
    name: APP_NAME
    required: true
    value: ""
  - displayName: App version
    name: APP_VERSION
    required: true
    value: ""
  - name: AMBIENTE
    required: true
    value: ""
  - name: REGISTRY
    required: true
    value: ""
  - name: SERVICE_ACCOUNT
    required: true
    value: ""
  - name: PULL_SECRET
    required: true
    value: ""
message: "App access URL: https://${APP_NAME}-dinersclub-migracion-${AMBIENTE}.apps.din-ros-can-dev.9gqx.p1.openshiftapps.com"

```

---

File ends here
File starts here
### 📝 `openshift/template.yaml`

**Size**: 9,723 characters

```yaml
apiVersion: template.openshift.io/v1
kind: Template
metadata:
  annotations:
    description: OpenShift template
    tags: "instant-${APP_NAME},${APP_NAME}"
  name: ${APP_NAME}
parameters:
  - displayName: App name
    name: APP_NAME
    required: true
    value: ""
  - displayName: App version
    name: APP_VERSION
    required: true
    value: ""
  - name: AMBIENTE
    required: true
    value: ""
  - name: REGISTRY
    required: true
    value: ""
message: "App access URL: https://${APP_NAME}-${OPENSHIFT_NAMESPACE}-${AMBIENTE}.apps.din-ros-can-dev.9gqx.p1.openshiftapps.com"
---
apiVersion: v1
kind: Service
metadata:
  labels:
    app: ${APP_NAME}
  name: ${APP_NAME}
spec:
  ports:
    - name: "${APP_NAME}-http"
      port: 8080
      protocol: TCP
      targetPort: 8080
    - name: "${APP_NAME}-grpc"
      port: 9000
      protocol: TCP
      targetPort: 9000
  selector:
    app: ${APP_NAME}
    deploymentconfig: ${APP_NAME}
  sessionAffinity: None
  type: ClusterIP
---
apiVersion: v1
kind: Route
metadata:
  annotations:
    description: Route http service.
  labels:
    app: ${APP_NAME}
  name: ${APP_NAME}
spec:
  port:
    targetPort: "${APP_NAME}-http"
  tls:
    termination: edge
  to:
    kind: Service
    name: ${APP_NAME}
---
apiVersion: v1
kind: DeploymentConfig
metadata:
  labels:
    app: ${APP_NAME}
    deploymentconfig: ${APP_NAME}
  name: ${APP_NAME}
spec:
  replicas: ${MIN_REPLICA}
  selector:
    app: ${APP_NAME}
    deploymentconfig: ${APP_NAME}
  strategy:
    resources: 
      limits:
        cpu: ${CPU_LIM}
        memory: ${MEM_LIM}
      requests:
        cpu: ${CPU_REQ}
        memory: ${MEM_REQ}
    rollingParams:
      intervalSeconds: 1
      maxSurge: 25%
      maxUnavailable: 0
      timeoutSeconds: 600
      updatePeriodSeconds: 1
    type: Rolling
  template:
    metadata:
      creationTimestamp: null
      labels:
        app: ${APP_NAME}
        deploymentconfig: ${APP_NAME}
      annotations:
        sidecar.istio.io/inject: "true"
    spec:${TEMPLATE_AMBIENTE_OPC}
      containers:
        - env:
            - name: APP_NAME
              value: "${APP_NAME}"
            - name: APP_VERSION
              value: "${APP_VERSION}"
            - name: AMBIENTE
              value: "${AMBIENTE}"
            - name: AS_400_URL
              valueFrom:
               configMapKeyRef:
                name: configuraciones-microservicios-conectores
                key: conector.as400.gestor.url
            - name: AS_400_SCOPE
              valueFrom:
               configMapKeyRef:
                name: configuraciones-microservicios-conectores
                key: conector.as400.gestor.scope
            - name: AS_400_TIMEOUT
              valueFrom:
               configMapKeyRef:
                name: configuraciones-microservicios-conectores
                key: conector.as400.gestor.timeout
            - name: CRIPTOGRAFIA_CANAL_PATH
              valueFrom:
               configMapKeyRef:
                name: criptografia-microservicios
                key: llaves.criptograficas.canal.ruta
            - name: CRIPTOGRAFIA_APLICACION_CANAL_PATH
              valueFrom:
               configMapKeyRef:
                name: criptografia-microservicios
                key: llaves.criptograficas.aplicacion.canal.ruta
            - name: LLAVES_SIMETRICA_TAMANIO
              valueFrom:
                configMapKeyRef:
                  name: ${APP_NAME_CONF}
                  key: llave.simetrica.tamanio
            - name: MQ_HOST
              valueFrom:
               secretKeyRef:
                name: activemq
                key: host
            - name: MQ_USER
              valueFrom:
               secretKeyRef:
                name: activemq
                key: usuario
            - name: MQ_PASSWORD
              valueFrom:
               secretKeyRef:
                name: activemq
                key: clave
            - name: MQ_PORT
              valueFrom:
               secretKeyRef:
                name: activemq
                key: puerto
            - name: PATH_LOGS_MS_CONTINGENCIA
              valueFrom:
               configMapKeyRef:
                name: configuracion-logs
                key: microservicios.path.logs
            - name: FLAG_HEALTH_CHECK
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: flag.healthcheck
            - name: USUARIOS_CONF
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: usuarios
            - name: OTEL_EXPORTER_OTLP_ENDPOINT
              valueFrom:
               configMapKeyRef:
                name: opentelemetry
                key: host
            - name: OTEL_NAMESPACE
              valueFrom:
               configMapKeyRef:
                name: opentelemetry
                key: namespace
            - name: AS400_BCNAMS062_HOSTNAME
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.hostname
            - name: AS400_BCNAMS062_MODULO_RPG
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.moduloRPG
            - name: AS400_BCNAMS062_PROGRAMA_CONSULTA
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.programa.consultar
            - name: AS400_BCNAMS062_PROGRAMA_GRABAR
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.programa.grabar
            - name: AS400_BCNAMS062_LIBRARY_LIST
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.libraryList
            - name: AS400_BCNAMS062_RUTA_PATH
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.rutaPath
            - name: AS400_BCNAMS062_COMANDO_RPG
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.comandoRPG
            - name: AS400_BCNAMS062_LONGITUD_SALIDA_CONSULTAR
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.longitudSalida.consultar
            - name: AS400_BCNAMS062_LONGITUD_SALIDA_GRABAR
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.longitudSalida.grabar
            - name: AS400_BCNAMS062_LIMPIAR_CACHE
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: as400.bcnams062.limpiarCache
            - name: MSL_TRANSFERENCIA_FONDOS
              valueFrom:
               configMapKeyRef:
                name: ${APP_NAME_CONF}
                key: msl.tranferencia.fondos
            - name: MSL_TRANSFERENCIA_TARJETAS
              valueFrom:
                configMapKeyRef:
                  name: ${APP_NAME_CONF}
                  key: msl.tranferencia.tarjetas
          image: "${REGISTRY}"
          imagePullPolicy: Always
          name: ${APP_NAME}
          ports:
            - containerPort: 8080
              protocol: TCP
            - containerPort: 9000
              protocol: TCP
          livenessProbe:
            failureThreshold: 3
            httpGet:
              path: q/health/live
              port: 8080
            initialDelaySeconds: ${INITIAL_DELAY}
            periodSeconds: 20
            successThreshold: 1
            timeoutSeconds: 5
          readinessProbe:
            failureThreshold: 3
            httpGet:
              path: q/health/ready
              port: 8080
            initialDelaySeconds: ${INITIAL_DELAY}
            periodSeconds: 20
            successThreshold: 1
            timeoutSeconds: 5
          volumeMounts:
            - mountPath: "/var/llaves-criptograficas-canal/"
              name: llaves-criptograficas-canal
            - mountPath: "/var/llaves-criptograficas-aplicacion-canal/"
              name: llaves-criptograficas-aplicacion-canal
            - mountPath: "/var/opt/logs-ms/"
              name: path-microservicio-logs
          resources:
            limits:
              cpu: ${CPU_LIM}
              memory: ${MEM_LIM}
            requests:
              cpu: ${CPU_REQ}
              memory: ${MEM_REQ}
          terminationMessagePath: /dev/termination-log
      dnsPolicy: ClusterFirst
      volumes:
        - name: llaves-criptograficas-canal
          secret:
            secretName: administracion-llaves-canal
        - name: llaves-criptograficas-aplicacion-canal
          secret:
            secretName: administracion-llaves-aplicacion-canal
        - name: path-microservicio-logs
          emptyDir: {}
      restartPolicy: Always
      securityContext: {}
      terminationGracePeriodSeconds: 30
  triggers:
  - type: ConfigChange
---
apiVersion: autoscaling/v2beta2
kind: HorizontalPodAutoscaler
metadata:
  name: ${APP_NAME}
spec:
  scaleTargetRef:
    apiVersion: apps.openshift.io/v1
    kind: DeploymentConfig
    name: ${APP_NAME}
  minReplicas: ${MIN_REPLICA}
  maxReplicas: ${MAX_REPLICA}
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          averageUtilization: ${AVE_CPU}
          type: Utilization
    - type: Resource
      resource:
        name: memory
        target:
          averageUtilization: ${AVE_MEMORY}
          type: Utilization

```

---

File ends here
File starts here
### 📝 `openshift/test/Restful_Health_Check_Collection.json`

**Size**: 1,596 characters

```json
{
	"info": {
		"_postman_id": "0c18326c-c56c-4a1e-ad4d-d61d8adee484",
		"name": "Restful_Health_Check_Collection",
		"schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json"
	},
	"item": [
		{
			"name": "Health Check",
			"item": [
				{
					"name": "health",
					"event": [
						{
							"listen": "test",
							"script": {
								"exec": [
									"pm.test(\"Status UP\", () => {\r",
									"    var jsonData = pm.response.json()\r",
									"    pm.expect(jsonData.status).to.equal(\"UP\")\r",
									"})"
								],
								"type": "text/javascript"
							}
						},
						{
							"listen": "prerequest",
							"script": {
								"exec": [
									""
								],
								"type": "text/javascript"
							}
						}
					],
					"request": {
						"method": "GET",
						"header": [],
						"url": {
							"raw": "{{URL_HEALTH_CHECK}}",
							"host": [
								"{{URL_HEALTH_CHECK}}"
							]
						}
					},
					"response": []
				}
			],
			"event": [
				{
					"listen": "prerequest",
					"script": {
						"type": "text/javascript",
						"exec": [
							""
						]
					}
				},
				{
					"listen": "test",
					"script": {
						"type": "text/javascript",
						"exec": [
							"pm.test(\"Status code is 200\", () => pm.response.to.have.status(200))",
							""
						]
					}
				}
			]
		}
	],
	"event": [
		{
			"listen": "prerequest",
			"script": {
				"type": "text/javascript",
				"exec": [
					""
				]
			}
		},
		{
			"listen": "test",
			"script": {
				"type": "text/javascript",
				"exec": [
					""
				]
			}
		}
	]
}





```

---

File ends here
File starts here
### 📝 `pom.xml`

**Size**: 8,052 characters

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0"
	xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
	xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
	<modelVersion>4.0.0</modelVersion>
	<groupId>ec.com.dinersclub.dddmodules</groupId>
	<artifactId>msd-pro-tar-dc-abonos-diferidos</artifactId>
	<version>0.0.0</version>
	<name>msd-pro-tar-dc-abonos-diferidos</name>
	<description>Microservicio para la consulta de informacion de Categorias,
		Establecimientos y Subcategorias</description>
	<packaging>pom</packaging>

	<modules>
		<module>infrastructure</module>
		<module>application</module>
		<module>domain</module>
	</modules>

	<!-- start properties maven repository -->
	<properties>
		<compiler-plugin.version>3.9.0</compiler-plugin.version>
		<maven.compiler.parameters>true</maven.compiler.parameters>
		<maven.compiler.source>11</maven.compiler.source>
		<maven.compiler.target>11</maven.compiler.target>
		<project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
		<project.reporting.outputEncoding>UTF-8</project.reporting.outputEncoding>
		<quarkus-plugin.version>2.9.0.Final</quarkus-plugin.version>
		<quarkus.platform.artifact-id>quarkus-bom</quarkus.platform.artifact-id>
		<quarkus.platform.group-id>io.quarkus</quarkus.platform.group-id>
		<quarkus.platform.version>2.9.0.Final</quarkus.platform.version>
		<surefire-plugin.version>3.0.0-M5</surefire-plugin.version>
		<docker-plugin.version>0.38.1</docker-plugin.version>
		<logstash.logback.encoder.version>6.6</logstash.logback.encoder.version>
		<logback.classic.version>1.2.3</logback.classic.version>
		<jacoco.version>0.8.8</jacoco.version>
		<jt400.version>10.4</jt400.version>
	</properties>
	<!-- end properties maven repository -->

	<dependencyManagement>
		<dependencies>
			<dependency>
				<groupId>${quarkus.platform.group-id}</groupId>
				<artifactId>${quarkus.platform.artifact-id}</artifactId>
				<version>${quarkus.platform.version}</version>
				<type>pom</type>
				<scope>import</scope>
			</dependency>
		</dependencies>
	</dependencyManagement>

	<dependencies>
		<dependency>
			<groupId>org.jboss.slf4j</groupId>
			<artifactId>slf4j-jboss-logmanager</artifactId>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-logging-json</artifactId>
		</dependency>
		<dependency>
			<groupId>org.apache.camel.quarkus</groupId>
			<artifactId>camel-quarkus-gson</artifactId>
			<version>2.1.0</version>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-grpc</artifactId>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-smallrye-reactive-messaging-amqp</artifactId>
		</dependency>

		<!-- Componentes requiridos para los  -->
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-smallrye-openapi</artifactId>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-smallrye-metrics</artifactId>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-smallrye-fault-tolerance</artifactId>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-smallrye-health</artifactId>
		</dependency>

		<!-- Se requiere solo para la implementación del consumo SOAP -->
		<dependency>
			<groupId>org.apache.camel.quarkus</groupId>
			<artifactId>camel-quarkus-soap</artifactId>
			<version>2.1.0</version>
		</dependency>

		<dependency>
			<groupId>ec.com.dinersclub.dto</groupId>
			<artifactId>microservicios-negocio</artifactId>
			<version>1.1.2-SNAPSHOT</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.dto</groupId>
			<artifactId>conector-rest</artifactId>
			<version>1.0.9-SNAPSHOT</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.excepciones</groupId>
			<artifactId>excepciones-microservicios</artifactId>
			<version>1.0.4</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.validadores</groupId>
			<artifactId>cg-validador-entrada</artifactId>
			<version>0.0.8-SNAPSHOT</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.dto</groupId>
			<artifactId>microservicios-conector-as400</artifactId>
			<version>1.2.4-SNAPSHOT</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.logs</groupId>
			<artifactId>cg-logs-microservicios</artifactId>
			<version>0.0.5-SNAPSHOT</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.criptografia</groupId>
			<artifactId>cg-simetrico-AES256</artifactId>
			<version>1.0.3-SNAPSHOT</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.criptografia</groupId>
			<artifactId>cg-asimetrico-rsa</artifactId>
			<version>0.0.4-SNAPSHOT</version>
		</dependency>
		<dependency>
			<groupId>ec.com.dinersclub.dto</groupId>
			<artifactId>cg-dto-t24</artifactId>
			<version>0.0.1-SNAPSHOT</version>
		</dependency>

		<!-- OpenTelemetry "Core" Components NO BORRAR -->
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-opentelemetry-exporter-otlp</artifactId>
		</dependency>

	</dependencies>

	<!-- start properties maven repository -->
	<build>
		<plugins>
			<plugin>
				<groupId>io.quarkus</groupId>
				<artifactId>quarkus-maven-plugin</artifactId>
				<version>${quarkus-plugin.version}</version>
				<extensions>true</extensions>
				<executions>
					<execution>
						<goals>
							<goal>build</goal>
							<goal>generate-code</goal>
							<goal>generate-code-tests</goal>
						</goals>
					</execution>
				</executions>
			</plugin>
			<plugin>
				<artifactId>maven-compiler-plugin</artifactId>
				<version>${compiler-plugin.version}</version>
			</plugin>
			<plugin>
				<groupId>org.jboss.jandex</groupId>
				<artifactId>jandex-maven-plugin</artifactId>
				<version>1.2.2</version>
				<executions>
					<execution>
						<id>make-index</id>
						<goals>
							<goal>jandex</goal>
						</goals>
					</execution>
				</executions>
			</plugin>
			<plugin>
				<groupId>org.apache.maven.plugins</groupId>
				<artifactId>maven-release-plugin</artifactId>
				<configuration>
					<tagNameFormat>v@{project.version}</tagNameFormat>
					<autoVersionSubmodules>true</autoVersionSubmodules>
				</configuration>
			</plugin>
			<plugin>
				<artifactId>maven-surefire-plugin</artifactId>
				<version>${surefire-plugin.version}</version>
				<configuration>
					<systemPropertyVariables>
						<java.util.logging.manager>
							org.jboss.logmanager.LogManager</java.util.logging.manager>
						<maven.home>${maven.home}</maven.home>
					</systemPropertyVariables>
				</configuration>
			</plugin>
		</plugins>
	</build>
	<profiles>
		<profile>
			<id>native</id>
			<activation>
				<property>
					<name>native</name>
				</property>
			</activation>
			<build>
				<plugins>
					<plugin>
						<artifactId>maven-failsafe-plugin</artifactId>
						<version>${surefire-plugin.version}</version>
						<executions>
							<execution>
								<goals>
									<goal>integration-test</goal>
									<goal>verify</goal>
								</goals>
								<configuration>
									<systemPropertyVariables>
										<native.image.path>
											${project.build.directory}/${project.build.finalName}-runner</native.image.path>
										<java.util.logging.manager>
											org.jboss.logmanager.LogManager</java.util.logging.manager>
										<maven.home>${maven.home}</maven.home>
									</systemPropertyVariables>
								</configuration>
							</execution>
						</executions>
					</plugin>
				</plugins>
			</build>
			<properties>
				<quarkus.package.type>native</quarkus.package.type>
			</properties>
		</profile>
	</profiles>
	<!-- end properties maven repository -->

	<distributionManagement>
		<snapshotRepository>
			<id>dinersclub-dev-snapshots</id>
			<url>${url.snapshots}</url>
		</snapshotRepository>
		<repository>
			<id>dinersclub-dev-releases</id>
			<url>${url.releases}</url>
		</repository>
	</distributionManagement>

</project>
```

---

File ends here
File starts here
### 📝 `sonar/maven-sonar-project.properties`

**Size**: 213 characters

```text
# Maven
sonar.sources=application/src/main/java/, domain/src/main/java/, infrastructure/src/main/java/
sonar.exclusions=**/*Test.java
sonar.java.binaries=application/target/ 
sonar.tests=application/src/test/java/
```

---

File ends here
File starts here
### 📝 `test/features/1-basic.feature`

**Size**: 883 characters

```text
@basic-operations
Feature:
    Testing the CRUD Operations
        
    @POST_create_record    
    Scenario: Create a User Record
        Given I set body to {"id": 700,"category": {"id": 0,"name": "string"},"name": "doggie","photoUrls": ["string"],"tags": [{"id": 0,"name": "string"}],"status": "Active"}
        And I set headers to
	      | name          | value 			 |
	      | Content-Type  | application/json |
        When I POST to /petstore/v2/pet
        Then response code should be 200
        And response body path $.id should be 700
        And response body path $.name should be doggie
        And response body path $.status should be Active
    
    @GET_specific_record    
    Scenario: retrieve a specific user record
        Given I set Content-type header to application/json
        When I GET /petstore/v2/pet/700
        Then response code should be 200



```

---

File ends here
File starts here
### 📝 `test/features/2-error.feature`

**Size**: 1,409 characters

```text
@error-scenarios
Feature:
    Testing the Error Scenarios

    @Error_missing_phone    
    Scenario: error check
        Given I set body to {"id": "x","category": {"id": 0,"name": "string"},"name": "doggie","photoUrls": ["string"],"tags": [{"id": 0,"name": "string"}],"status": "Active"}
        And I set headers to
	      | name          | value 			 |
	      | Content-Type  | application/json |
        When I POST to /petstore/v2/pet
        Then response code should be 500
        And response body path $.message should be something bad happened


    @Error_invalid_id
    Scenario: Invalid ID returns 404 code response
        Given I set Content-type header to application/json
        When I GET /petstore/v2/pet/invalid_id
        Then response code should be 404
        And response body path $.message should be java.lang.NumberFormatException: For input string: \"invalid_id\"

    @Error_fault_rule
    Scenario: Invalid String length returns custom error response
        Given I set body to {"id": x,"category": {"id": 0,"name": "string"},"name": "doggie","photoUrls": ["string"],"tags": [{"id": 0,"name": "string"}],"status": "Active"}
        And I set headers to
	      | name          | value 			 |
	      | Content-Type  | application/json |
        When I POST to /petstore/v2/pet
        Then response code should be 400
        And response body path $.message should be bad input
```

---

File ends here
File starts here
### 📝 `test/features/3-security.feature`

**Size**: 1,330 characters

```text
@security-checks
Feature:
    Testing Secuirty Policies
        
    @JWT_security    
    Scenario: update a record
        Given I set Content-type header to application/json
        When I POST to /security/jwt
        Then response code should be 200
        And I store the value of body path $.jwt as access token
        And I set bearer token
        When I set body to {"id": 700,"category": {"id": 0,"name": "string"},"name": "cat","photoUrls": ["string"],"tags": [{"id": 0,"name": "string"}],"status": "Active"}
        And I set headers to
          | name          | value            |
          | Content-Type  | application/json |
        When I PUT /petstore/v2/pet
        Then response code should be 200
        And response body path $.name should be cat
    
    @OAuth_security
    Scenario: delete a record which needs oauth access token
        Given I have basic authentication credentials CX5pR4LCymtnwFHtDTxMk7JQUU13py15 and Q4VRq0Gm1c6zIONH
        When I POST to /security/oauth?grant_type=client_credentials
        Then response code should be 200
        And I store the value of body path $.access_token as access token
        And I set bearer token
        When I DELETE /petstore/v2/pet/700
        Then response code should be 200
        And response body path $.message should be 700








```

---

File ends here
File starts here
### 📝 `test/features/step_definitions/apickli-gherkin.js`

**Size**: 53 characters

```javascript
module.exports = require('apickli/apickli-gherkin');

```

---

File ends here
File starts here
### 📝 `test/features/support/init.js`

**Size**: 357 characters

```javascript
'use strict';

const apickli = require('apickli/apickli.js');
const {Before, setDefaultTimeout} = require('cucumber');


Before(function () {
    this.apickli = new apickli.Apickli('https', 'amer-demo16-test.apigee.net');
    this.apickli.addRequestHeader('Cache-Control', 'no-cache');
});
setDefaultTimeout(function () {
    60 * 1000; // this is in ms
});
```

---

File ends here
File starts here
### 📝 `test/package.json`

**Size**: 1,140 characters

```json
{
    "name": "apickli",
    "version": "2.3.2",
    "description": "Collection of utility functions and a gherkin framework for REST API integration testing based on cucumber.js",
    "main": "apickli.js",
    "readme": "README.md",
    "repository": {
        "type": "git",
        "url": "https://github.com/apickli/apickli.git"
    },
    "scripts": {
        "test": "cucumber-js -f json:reports.json"
    },
    "keywords": [
        "cucumber.js",
        "integration",
        "rest",
        "api"
    ],
    "license": "MIT",
    "dependencies": {
        "apickli": "latest",
        "is-my-json-valid": "^2",
        "JSONPath": "^0",
        "path": "^0",
        "prettyjson": "^1",
        "request": "^2",
        "swagger-tools": "^0",
        "xmldom": "0.5.0",
        "xpath.js": "^1"
    },
    "devDependencies": {
        "argv": "^0",
        "cucumber": "^5",
        "cucumber-html-reporter": "^4",
        "eslint": "^5",
        "eslint-config-google": "^0",
        "fs-extra": "^7",
        "gulp": "^4",
        "gulp-cucumber": "^0",
        "gulp-eslint": "^5",
        "gulp4-run-sequence": "^0"
    }
}

```

---

File ends here