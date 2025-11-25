# Directory Content: msd-pro-pag-servcategoria-consulta

Generated on: 2025-10-01 18:02:32

## 📊 Metadata

- **Total Documents**: 252
- **Processed Text Files**: 240
- **Skipped Files**: 12
- **Error Files**: 0
- **Total Characters**: 494,230
- **Encoding Used**: utf-8

### File Types Breakdown

- **.java**: 180 files
- **.yaml**: 14 files
- **.properties**: 12 files
- **.json**: 8 files
- **.xml**: 8 files
- **.feature**: 6 files
- **(no extension)**: 4 files
- **.js**: 4 files
- **.jvm**: 2 files
- **.legacy-jar**: 2 files
- **.native**: 2 files
- **.native-distroless**: 2 files
- **.proto**: 2 files
- **.json_**: 2 files
- **.yml**: 2 files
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
- .yml

## 📁 Directory Structure

```
msd-pro-pag-servcategoria-consulta/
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
│   │   │   │                       │       ├── IServiciosCategoriaFiltroQueryService.java (723.0B)
│   │   │   │                       │       ├── IServiciosCategoriaQueryService.java (711.0B)
│   │   │   │                       │       ├── IServiciosEstablecimientoQueryService.java (747.0B)
│   │   │   │                       │       ├── IServiciosSubCategoriaQueryService.java (735.0B)
│   │   │   │                       │       ├── ServiciosCategoriaFiltroQueryServiceImpl.java (1.3KB)
│   │   │   │                       │       ├── ServiciosCategoriaQueryServiceImpl.java (1.3KB)
│   │   │   │                       │       ├── ServiciosEstablecimientoQueryServiceImpl.java (1.4KB)
│   │   │   │                       │       └── ServiciosSubCategoriaQueryServiceImpl.java (1.3KB)
│   │   │   │                       ├── grpc
│   │   │   │                       │   └── ServiciosCategoriaGrpcResource.java (9.4KB)
│   │   │   │                       └── rest
│   │   │   │                           ├── ConsultaServiciosCategoriaFiltroResource.java (2.0KB)
│   │   │   │                           ├── ConsultaServiciosCategoriaResource.java (2.0KB)
│   │   │   │                           ├── ConsultaServiciosEstablecimientoResource.java (2.1KB)
│   │   │   │                           └── ConsultaServiciosSubCategoriaResource.java (2.0KB)
│   │   │   ├── proto
│   │   │   │   └── servicios.proto (1.7KB)
│   │   │   └── resources
│   │   │       ├── META-INF
│   │   │       │   └── openapi.json_ (13.5KB)
│   │   │       └── application-dev.properties (971.0B)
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
│   │                               ├── consultaservcat
│   │                               │   └── model
│   │                               │       ├── Categorias.java (2.2KB)
│   │                               │       ├── DinBodyRequestServiciosCategoria.java (3.7KB)
│   │                               │       └── DinBodyResponseServiciosCategoria.java (742.0B)
│   │                               ├── consultaservcatfil
│   │                               │   └── model
│   │                               │       ├── DinBodyRequestServiciosCategoria.java (3.9KB)
│   │                               │       ├── DinBodyResponseServiciosCategoria.java (723.0B)
│   │                               │       ├── Empresas.java (2.7KB)
│   │                               │       └── Servicios.java (1.6KB)
│   │                               ├── consultaservest
│   │                               │   └── model
│   │                               │       ├── Comercios.java (2.9KB)
│   │                               │       ├── DinBodyRequestServiciosEstablecimiento.java (4.7KB)
│   │                               │       └── DinBodyResponseServiciosEstablecimiento.java (734.0B)
│   │                               ├── consultaservsubcat
│   │                               │   └── model
│   │                               │       ├── DinBodyRequestServiciosSubCategoria.java (6.1KB)
│   │                               │       ├── DinBodyResponseServiciosSubCategoria.java (734.0B)
│   │                               │       ├── Marcas.java (1.5KB)
│   │                               │       └── Servicios.java (3.7KB)
│   │                               └── repository
│   │                                   ├── IServiciosCategoriaFiltroRepository.java (670.0B)
│   │                                   ├── IServiciosCategoriaRepository.java (658.0B)
│   │                                   ├── IServiciosEstablecimientoRepository.java (695.0B)
│   │                                   └── IServiciosSubCategoriaRepository.java (683.0B)
│   └── pom.xml (606.0B)
├── infrastructure
│   ├── src
│   │   └── main
│   │       ├── java
│   │       │   └── ec
│   │       │       └── com
│   │       │           └── dinersclub
│   │       │               └── dddmodules
│   │       │                   └── infrastructure
│   │       │                       ├── consultaservcat
│   │       │                       │   └── model
│   │       │                       │       ├── Afcrm117Entrada.java (2.5KB)
│   │       │                       │       ├── Afcrm117Salida.java (1.9KB)
│   │       │                       │       ├── CategoriaDatos.java (1.8KB)
│   │       │                       │       ├── CategoriasSalida.java (767.0B)
│   │       │                       │       ├── DinBodyAfcrm117Entrada.java (790.0B)
│   │       │                       │       └── DinBodyAfcrm117Salida.java (776.0B)
│   │       │                       ├── consultaservcatfil
│   │       │                       │   └── model
│   │       │                       │       ├── Afcrm117Entrada.java (2.7KB)
│   │       │                       │       ├── Afcrm117Salida.java (1.9KB)
│   │       │                       │       ├── DinBodyAfcrm117Entrada.java (791.0B)
│   │       │                       │       ├── DinBodyAfcrm117Salida.java (777.0B)
│   │       │                       │       ├── EmpresaDatos.java (1.1KB)
│   │       │                       │       ├── EmpresasSalida.java (744.0B)
│   │       │                       │       ├── ServicioDatos.java (883.0B)
│   │       │                       │       └── ServiciosSalida.java (596.0B)
│   │       │                       ├── consultaservest
│   │       │                       │   └── model
│   │       │                       │       ├── Afcrm119Entrada.java (4.3KB)
│   │       │                       │       ├── Afcrm119Salida.java (2.2KB)
│   │       │                       │       ├── ComercioDatos.java (3.4KB)
│   │       │                       │       ├── ComerciosSalida.java (754.0B)
│   │       │                       │       ├── DinBodyAfcrm119Entrada.java (792.0B)
│   │       │                       │       └── DinBodyAfcrm119Salida.java (779.0B)
│   │       │                       ├── consultaservfilt
│   │       │                       │   └── model
│   │       │                       │       ├── Bafcrm119Entrada.java (2.6KB)
│   │       │                       │       ├── Bafcrm119Salida.java (1.9KB)
│   │       │                       │       ├── DinBodyBafcrm119Entrada.java (808.0B)
│   │       │                       │       ├── DinBodyBafcrm119Salida.java (795.0B)
│   │       │                       │       ├── EmpresaDatos.java (777.0B)
│   │       │                       │       ├── EmpresasSalida.java (776.0B)
│   │       │                       │       ├── EmpresaSubDatos.java (2.5KB)
│   │       │                       │       ├── ServicioDatos.java (1.4KB)
│   │       │                       │       └── ServiciosSalida.java (757.0B)
│   │       │                       ├── consultaservsubcat
│   │       │                       │   └── model
│   │       │                       │       ├── Afcrm101Entrada.java (4.3KB)
│   │       │                       │       ├── Afcrm101Salida.java (1.9KB)
│   │       │                       │       ├── DinBodyAfcrm101Entrada.java (794.0B)
│   │       │                       │       ├── DinBodyAfcrm101Salida.java (780.0B)
│   │       │                       │       ├── MarcaDatos.java (1.3KB)
│   │       │                       │       ├── MarcasSalida.java (715.0B)
│   │       │                       │       ├── ServicioDatos.java (3.4KB)
│   │       │                       │       └── ServiciosSalida.java (757.0B)
│   │       │                       ├── events
│   │       │                       │   └── logs
│   │       │                       │       └── LogManager.java (888.0B)
│   │       │                       ├── extensiones
│   │       │                       │   ├── Afcrm101Properties.java (1.6KB)
│   │       │                       │   ├── Afcrm117Properties.java (1.6KB)
│   │       │                       │   ├── Afcrm119Properties.java (1.6KB)
│   │       │                       │   ├── GeneralProperties.java (444.0B)
│   │       │                       │   ├── ObjectExt.java (975.0B)
│   │       │                       │   └── StringExt.java (802.0B)
│   │       │                       ├── propiedades
│   │       │                       │   ├── Afcrm117Properties.java (1.6KB)
│   │       │                       │   └── Bafcrm119Properties.java (1.6KB)
│   │       │                       ├── providers
│   │       │                       │   └── AS400ProviderMapper.java (1.9KB)
│   │       │                       ├── proxy
│   │       │                       │   ├── ConectorAs400Service.java (701.0B)
│   │       │                       │   └── ConectorAs400ServiceCalidad.java (711.0B)
│   │       │                       ├── repository
│   │       │                       │   ├── ServiciosCategoriaFiltroRepository.java (8.0KB)
│   │       │                       │   ├── ServiciosCategoriaRepository.java (4.9KB)
│   │       │                       │   ├── ServiciosEstablecimientoRepository.java (5.4KB)
│   │       │                       │   └── ServiciosSubCategoriaRepository.java (5.6KB)
│   │       │                       └── service
│   │       │                           ├── ServiciosCategoriaFiltroServiceImpl.java (1.2KB)
│   │       │                           ├── ServiciosCategoriaServiceImpl.java (5.2KB)
│   │       │                           ├── ServiciosEstablecimientoServiceImpl.java (6.4KB)
│   │       │                           └── ServiciosSubCategoriaServiceImpl.java (5.5KB)
│   │       └── resources
│   │           ├── META-INF
│   │           │   ├── microprofile-config-dev.properties (2.8KB)
│   │           │   └── microprofile-config-test.properties (2.7KB)
│   │           └── commons-logging.properties (160.0B)
│   └── pom.xml (825.0B)
├── openshift
│   ├── bk
│   │   ├── msd-pro-pag-servcategoria-consulta-gsf.yaml (3.6KB)
│   │   └── version-gsf (4.0B)
│   ├── test
│   │   └── Restful_Health_Check_Collection.json (1.7KB)
│   ├── configmap.cal.yaml (216.0B)
│   ├── configmap.dev.yaml (216.0B)
│   ├── configmap.gsf.yaml (216.0B)
│   ├── configmap.prod.yaml (210.0B)
│   ├── template-prod.yaml (6.5KB)
│   └── template.yaml (6.3KB)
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
├── azure-pipelines.yml (474.0B)
├── Jenkinsfile (15.9KB)
├── pom.xml (7.0KB)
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

**Size**: 5,902 characters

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
		<artifactId>msd-pro-pag-servcategoria-consulta</artifactId>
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
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/IServiciosCategoriaFiltroQueryService.java`

**Size**: 704 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

/**
 * 
 * @author Oscar Morocho
 *
 */
public interface IServiciosCategoriaFiltroQueryService {

	ResponseMs<DinBodyResponseServiciosCategoria> consultarServiciosCategoria(RequestMs<DinBodyRequestServiciosCategoria> command)
			throws AbstractMsExcepcion, IllegalAccessException;

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/IServiciosCategoriaQueryService.java`

**Size**: 692 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

/**
 * 
 * @author Oscar Morocho
 *
 */
public interface IServiciosCategoriaQueryService {

	ResponseMs<DinBodyResponseServiciosCategoria> consultarServiciosCategoria(RequestMs<DinBodyRequestServiciosCategoria> command)
			throws AbstractMsExcepcion, IllegalAccessException;

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/IServiciosEstablecimientoQueryService.java`

**Size**: 728 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyRequestServiciosEstablecimiento;
import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyResponseServiciosEstablecimiento;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

/**
 * 
 * @author Oscar Morocho
 *
 */
public interface IServiciosEstablecimientoQueryService {

	ResponseMs<DinBodyResponseServiciosEstablecimiento> consultarServiciosEstablecimiento(RequestMs<DinBodyRequestServiciosEstablecimiento> command)
			throws AbstractMsExcepcion, IllegalAccessException;

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/IServiciosSubCategoriaQueryService.java`

**Size**: 716 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyRequestServiciosSubCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyResponseServiciosSubCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

/**
 * 
 * @author Oscar Morocho
 *
 */
public interface IServiciosSubCategoriaQueryService {

	ResponseMs<DinBodyResponseServiciosSubCategoria> consultarServiciosSubCategoria(RequestMs<DinBodyRequestServiciosSubCategoria> command)
			throws AbstractMsExcepcion, IllegalAccessException;

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/ServiciosCategoriaFiltroQueryServiceImpl.java`

**Size**: 1,320 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.repository.IServiciosCategoriaFiltroRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerException;
import ec.com.dinersclub.validador.violation.SimpleValidator;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

@ApplicationScoped
public class ServiciosCategoriaFiltroQueryServiceImpl implements IServiciosCategoriaFiltroQueryService {

	@Inject
	IServiciosCategoriaFiltroRepository iServiciosCategoriaFiltroRepository;

	@Inject
	SimpleValidator simpleValidator;

	@Override
	@DinLoggerException
	public ResponseMs<DinBodyResponseServiciosCategoria> consultarServiciosCategoria(
			RequestMs<DinBodyRequestServiciosCategoria> command) throws AbstractMsExcepcion, IllegalAccessException {

		simpleValidator.ejecutar(command);

		return iServiciosCategoriaFiltroRepository.consultarServiciosCategoria(command);
	}

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/ServiciosCategoriaQueryServiceImpl.java`

**Size**: 1,278 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.repository.IServiciosCategoriaRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerException;
import ec.com.dinersclub.validador.violation.SimpleValidator;

@ApplicationScoped
public class ServiciosCategoriaQueryServiceImpl implements IServiciosCategoriaQueryService {

	@Inject
	IServiciosCategoriaRepository iServiciosCategoriaRepository;

	@Inject
	SimpleValidator simpleValidator;

	@Override
	@DinLoggerException
	public ResponseMs<DinBodyResponseServiciosCategoria> consultarServiciosCategoria(
			RequestMs<DinBodyRequestServiciosCategoria> command) throws AbstractMsExcepcion, IllegalAccessException {

		simpleValidator.ejecutar(command);

		return iServiciosCategoriaRepository.consultarServiciosCategoria(command);
	}

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/ServiciosEstablecimientoQueryServiceImpl.java`

**Size**: 1,350 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyRequestServiciosEstablecimiento;
import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyResponseServiciosEstablecimiento;
import ec.com.dinersclub.dddmodules.domain.repository.IServiciosEstablecimientoRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerException;
import ec.com.dinersclub.validador.violation.SimpleValidator;

@ApplicationScoped
public class ServiciosEstablecimientoQueryServiceImpl implements IServiciosEstablecimientoQueryService {

	@Inject
	IServiciosEstablecimientoRepository iServiciosEstablecimientoRepository;

	@Inject
	SimpleValidator simpleValidator;

	@Override
	@DinLoggerException
	public ResponseMs<DinBodyResponseServiciosEstablecimiento> consultarServiciosEstablecimiento(
			RequestMs<DinBodyRequestServiciosEstablecimiento> command) throws AbstractMsExcepcion, IllegalAccessException {

		simpleValidator.ejecutar(command);

		return iServiciosEstablecimientoRepository.consultarServiciosEstablecimiento(command);
	}

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/cqrs/queries/ServiciosSubCategoriaQueryServiceImpl.java`

**Size**: 1,320 characters

```java
package ec.com.dinersclub.dddmodules.application.cqrs.queries;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyRequestServiciosSubCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyResponseServiciosSubCategoria;
import ec.com.dinersclub.dddmodules.domain.repository.IServiciosSubCategoriaRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLoggerException;
import ec.com.dinersclub.validador.violation.SimpleValidator;

@ApplicationScoped
public class ServiciosSubCategoriaQueryServiceImpl implements IServiciosSubCategoriaQueryService {

	@Inject
	IServiciosSubCategoriaRepository iServiciosSubCategoriaRepository;

	@Inject
	SimpleValidator simpleValidator;

	@Override
	@DinLoggerException
	public ResponseMs<DinBodyResponseServiciosSubCategoria> consultarServiciosSubCategoria(
			RequestMs<DinBodyRequestServiciosSubCategoria> command) throws AbstractMsExcepcion, IllegalAccessException {

		simpleValidator.ejecutar(command);

		return iServiciosSubCategoriaRepository.consultarServiciosSubCategoria(command);
	}

}

```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/grpc/ServiciosCategoriaGrpcResource.java`

**Size**: 9,401 characters

```java
package ec.com.dinersclub.dddmodules.application.grpc;

import java.util.List;
import java.util.stream.Collectors;

import javax.inject.Inject;
import javax.inject.Singleton;

import ec.com.dinersclub.dddmodules.application.cqrs.queries.IServiciosCategoriaQueryService;
import ec.com.dinersclub.dddmodules.application.grpc.servicios.BodyResponseServiciosCategoria;
import ec.com.dinersclub.dddmodules.application.grpc.servicios.Error;
import ec.com.dinersclub.dddmodules.application.grpc.servicios.Header;
import ec.com.dinersclub.dddmodules.application.grpc.servicios.ServiciosCategoriaRequest;
import ec.com.dinersclub.dddmodules.application.grpc.servicios.ServiciosCategoriaResponse;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dddmodules.application.grpc.servicios.MutinyServiciosCategoriaGrpc;
import ec.com.dinersclub.dddmodules.application.grpc.servicios.PaginadoHeader;
import ec.com.dinersclub.dddmodules.application.grpc.servicios.Categorias;
import ec.com.dinersclub.dto.HeaderMs;
import ec.com.dinersclub.dto.IDinError;
import ec.com.dinersclub.dto.PaginadoMs;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import io.quarkus.grpc.GrpcService;
import io.smallrye.mutiny.Uni;

@Singleton
@GrpcService
public class ServiciosCategoriaGrpcResource extends MutinyServiciosCategoriaGrpc.ServiciosCategoriaImplBase {

	@Inject
	IServiciosCategoriaQueryService iServiciosCategoriaQueryService;

	@Override
	public Uni<ServiciosCategoriaResponse> consultarServiciosCategoria(ServiciosCategoriaRequest request) {

		RequestMs<DinBodyRequestServiciosCategoria> command = new RequestMs<>(this.generarHeaderMs(request));
		command.setDinBody(this.generarDinBodyResquestServiciosCategoria(request));

		ResponseMs<DinBodyResponseServiciosCategoria> responseServiciosCategoriaMs = new ResponseMs<>();
		ServiciosCategoriaResponse.Builder responseServiciosCategoriaGrpc = ServiciosCategoriaResponse.newBuilder();

		try {

			responseServiciosCategoriaMs = iServiciosCategoriaQueryService.consultarServiciosCategoria(command);

			responseServiciosCategoriaGrpc.setDinHeader(this.armarDinHeader(responseServiciosCategoriaMs));
			responseServiciosCategoriaGrpc.setDinBody(this.armarBodyResponseServiciosCategoria(responseServiciosCategoriaMs));
			responseServiciosCategoriaGrpc.setDinError(this.armarDinError(responseServiciosCategoriaMs));

			ServiciosCategoriaResponse itemResponse = responseServiciosCategoriaGrpc.build();
			return Uni.createFrom().item(itemResponse);

		} catch (AbstractMsExcepcion e) {

			responseServiciosCategoriaGrpc.setDinHeader(this.armarDinHeaderRequest(request));
			responseServiciosCategoriaGrpc.setDinError(this.armarIDinError(e.getDinError()));

			return Uni.createFrom().item(responseServiciosCategoriaGrpc.build());

		} catch (Exception e) {

			responseServiciosCategoriaGrpc.setDinHeader(this.armarDinHeaderRequest(request));
			responseServiciosCategoriaGrpc.setDinError(this.armarIDinError(ExcepcionMs.procesar(e)));

			return Uni.createFrom().item(responseServiciosCategoriaGrpc.build());
		}

	}

	private HeaderMs generarHeaderMs(ServiciosCategoriaRequest request) {
		HeaderMs dinHeader = new HeaderMs();
		dinHeader.setAplicacionId(request.getDinHeader().getAplicacionId());
		dinHeader.setCanalId(request.getDinHeader().getCanalId());
		dinHeader.setSesionId(request.getDinHeader().getSesionId());
		dinHeader.setDispositivo(request.getDinHeader().getDispositivo());
		dinHeader.setIdioma(request.getDinHeader().getIdioma());
		dinHeader.setPortalId(request.getDinHeader().getPortalId());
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
	
	private Header armarDinHeader(ResponseMs<DinBodyResponseServiciosCategoria> responseMs) {
		return Header.newBuilder().setAplicacionId(responseMs.getDinHeader().getAplicacionId())
				.setCanalId(responseMs.getDinHeader().getCanalId())
				.setSesionId(responseMs.getDinHeader().getSesionId())
				.setDispositivo(responseMs.getDinHeader().getDispositivo())
				.setIdioma(responseMs.getDinHeader().getIdioma())
				.setPortalId(responseMs.getDinHeader().getPortalId())
				.setUuid(responseMs.getDinHeader().getUuid())
				.setIp(responseMs.getDinHeader().getIp())
				.setHoraTransaccion(responseMs.getDinHeader().getHoraTransaccion())
				.setLlaveSimetrica(responseMs.getDinHeader().getLlaveSimetrica())
				.setUsuario(responseMs.getDinHeader().getUsuario()).setUuid(responseMs.getDinHeader().getUuid())
				.setPaginado(PaginadoHeader.newBuilder()
						.setCantRegistros(responseMs.getDinHeader().getPaginado().getCantRegistros())
						.setNumPagActual(responseMs.getDinHeader().getPaginado().getNumPagActual())
						.setNumTotalPag(responseMs.getDinHeader().getPaginado().getNumTotalPag()).build())
				.build();
	}
	
	private Header armarDinHeaderRequest(ServiciosCategoriaRequest request) {
		return Header.newBuilder().setAplicacionId(request.getDinHeader().getAplicacionId())
				.setCanalId(request.getDinHeader().getCanalId())
				.setSesionId(request.getDinHeader().getSesionId())
				.setDispositivo(request.getDinHeader().getDispositivo())
				.setIdioma(request.getDinHeader().getIdioma())
				.setPortalId(request.getDinHeader().getPortalId())
				.setUuid(request.getDinHeader().getUuid())
				.setIp(request.getDinHeader().getIp())
				.setHoraTransaccion(request.getDinHeader().getHoraTransaccion()).setIp(request.getDinHeader().getIp())
				.setLlaveSimetrica(request.getDinHeader().getLlaveSimetrica())
				.setUsuario(request.getDinHeader().getUsuario()).setUuid(request.getDinHeader().getUuid())
				.setPaginado(PaginadoHeader.newBuilder()
						.setCantRegistros(request.getDinHeader().getPaginado().getCantRegistros())
						.setNumPagActual(request.getDinHeader().getPaginado().getNumPagActual())
						.setNumTotalPag(request.getDinHeader().getPaginado().getNumTotalPag()).build())
				.build();
	}

	private DinBodyRequestServiciosCategoria generarDinBodyResquestServiciosCategoria(ServiciosCategoriaRequest request) {

		DinBodyRequestServiciosCategoria dinBodyResquestServiciosCategoria = new DinBodyRequestServiciosCategoria();
		dinBodyResquestServiciosCategoria.setTipoIdentificacion(request.getDinBody().getTipoIdentificacion());
		dinBodyResquestServiciosCategoria.setNumeroIdentificacion(request.getDinBody().getNumeroIdentificacion());
		dinBodyResquestServiciosCategoria
				.setCodCategoriaServicio(request.getDinBody().getCodCategoriaServicio());
		dinBodyResquestServiciosCategoria
				.setTipoPago(request.getDinBody().getTipoPago());
		return dinBodyResquestServiciosCategoria;
	}

	private BodyResponseServiciosCategoria armarBodyResponseServiciosCategoria(
			ResponseMs<DinBodyResponseServiciosCategoria> responseServiciosCategoria) {
		return BodyResponseServiciosCategoria.newBuilder()
				.addAllListaCategorias(this.obtenerServicios(responseServiciosCategoria)).build();
	}

	private List<Categorias> obtenerServicios(ResponseMs<DinBodyResponseServiciosCategoria> responseServiciosCategoria) {
		return responseServiciosCategoria.getDinBody().getListaCategorias().stream()
				.map(m -> Categorias.newBuilder().setCodigoCategoria(m.getCodigoCategoria())
						.setDescripcionCategoria(m.getDescripcionCategoria())
						.setDescripcionLargaCategoria(m.getDescripcionLargaCategoria())
						.setLinkImagen(m.getLinkImagen())
						.build())
				.collect(Collectors.toList());
	}

	private Error armarDinError(ResponseMs<DinBodyResponseServiciosCategoria> responseServiciosCategoria) {
		return Error.newBuilder().setTipo(responseServiciosCategoria.getDinError().getTipo())
				.setFecha(responseServiciosCategoria.getDinError().getFecha())
				.setCodigo(responseServiciosCategoria.getDinError().getCodigo())
				.setOrigen(responseServiciosCategoria.getDinError().getOrigen() != null ? responseServiciosCategoria.getDinError().getOrigen() : "")
				.setCodigoErrorProveedor(responseServiciosCategoria.getDinError().getCodigoErrorProveedor())
				.setMensaje(responseServiciosCategoria.getDinError().getMensaje())
				.setDetalle(responseServiciosCategoria.getDinError().getDetalle()).build();
	}

	private Error armarIDinError(IDinError iDinError) {
		return Error.newBuilder().setTipo(iDinError.getTipo())
				.setFecha(iDinError.getFecha())
				.setCodigo(iDinError.getCodigo())
				.setOrigen(iDinError.getOrigen() != null ? iDinError.getOrigen() : "")
				.setCodigoErrorProveedor(
						iDinError.getCodigoErrorProveedor() != null ? iDinError.getCodigoErrorProveedor() : "")
				.setMensaje(iDinError.getMensaje())
				.setDetalle(iDinError.getDetalle() != null ? iDinError.getDetalle() : "").build();
	}

}
```

---

File ends here
File starts here
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/rest/ConsultaServiciosCategoriaFiltroResource.java`

**Size**: 2,018 characters

```java
package ec.com.dinersclub.dddmodules.application.rest;

import ec.com.dinersclub.dddmodules.application.cqrs.queries.IServiciosCategoriaFiltroQueryService;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLogger;
import io.opentelemetry.api.trace.SpanKind;
import io.opentelemetry.extension.annotations.WithSpan;

import javax.annotation.security.PermitAll;
import javax.inject.Inject;
import javax.ws.rs.Consumes;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.Produces;
import javax.ws.rs.core.MediaType;
import javax.ws.rs.core.Response;

@Path("/productos/v1/servicios-categoria")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class ConsultaServiciosCategoriaFiltroResource {

	@Inject
	IServiciosCategoriaFiltroQueryService iServiciosCategoriaFiltroQueryService;

	@WithSpan(kind = SpanKind.SERVER)
	@POST
	@PermitAll
	@Path("/filtro")
	@DinLogger
	public Response consultarServiciosCategoriaFiltro(RequestMs<DinBodyRequestServiciosCategoria> query) {

		ResponseMs<DinBodyResponseServiciosCategoria> response;
		Response respuesta;

		try {

			respuesta = Response.ok().entity(iServiciosCategoriaFiltroQueryService.consultarServiciosCategoria(query)).build();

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
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/rest/ConsultaServiciosCategoriaResource.java`

**Size**: 1,979 characters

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

import ec.com.dinersclub.dddmodules.application.cqrs.queries.IServiciosCategoriaQueryService;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLogger;
import io.opentelemetry.api.trace.SpanKind;
import io.opentelemetry.extension.annotations.WithSpan;

@Path("/productos/v1/servicios-categoria")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class ConsultaServiciosCategoriaResource {

	@Inject
	IServiciosCategoriaQueryService iServiciosCategoriaQueryService;

	@WithSpan(kind = SpanKind.SERVER)
	@POST
	@PermitAll
	@Path("/consultar")
	@DinLogger
	public Response consultarServiciosCategoria(RequestMs<DinBodyRequestServiciosCategoria> query) {

		ResponseMs<DinBodyResponseServiciosCategoria> response;
		Response respuesta;

		try {

			respuesta = Response.ok().entity(iServiciosCategoriaQueryService.consultarServiciosCategoria(query)).build();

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
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/rest/ConsultaServiciosEstablecimientoResource.java`

**Size**: 2,051 characters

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

import ec.com.dinersclub.dddmodules.application.cqrs.queries.IServiciosEstablecimientoQueryService;
import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyRequestServiciosEstablecimiento;
import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyResponseServiciosEstablecimiento;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLogger;
import io.opentelemetry.api.trace.SpanKind;
import io.opentelemetry.extension.annotations.WithSpan;

@Path("/productos/v1/servicios-establecimiento")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class ConsultaServiciosEstablecimientoResource {

	@Inject
	IServiciosEstablecimientoQueryService iServiciosEstablecimientoQueryService;

	@WithSpan(kind = SpanKind.SERVER)
	@POST
	@PermitAll
	@Path("/consultar")
	@DinLogger
	public Response consultarServiciosEstablecimiento(RequestMs<DinBodyRequestServiciosEstablecimiento> query) {

		ResponseMs<DinBodyResponseServiciosEstablecimiento> response;
		Response respuesta;

		try {

			respuesta = Response.ok().entity(iServiciosEstablecimientoQueryService.consultarServiciosEstablecimiento(query)).build();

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
### 📝 `application/src/main/java/ec/com/dinersclub/dddmodules/application/rest/ConsultaServiciosSubCategoriaResource.java`

**Size**: 2,021 characters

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

import ec.com.dinersclub.dddmodules.application.cqrs.queries.IServiciosSubCategoriaQueryService;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyRequestServiciosSubCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyResponseServiciosSubCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.ExcepcionMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;
import ec.com.dinersclub.logs.anotaciones.DinLogger;
import io.opentelemetry.api.trace.SpanKind;
import io.opentelemetry.extension.annotations.WithSpan;

@Path("/productos/v1/servicios-subcategoria")
@Produces(MediaType.APPLICATION_JSON)
@Consumes(MediaType.APPLICATION_JSON)
public class ConsultaServiciosSubCategoriaResource {

	@Inject
	IServiciosSubCategoriaQueryService iServiciosSubCategoriaQueryService;

	@WithSpan(kind = SpanKind.SERVER)
	@POST
	@PermitAll
	@Path("/consultar")
	@DinLogger
	public Response consultarServiciosSubCategoria(RequestMs<DinBodyRequestServiciosSubCategoria> query) {

		ResponseMs<DinBodyResponseServiciosSubCategoria> response;
		Response respuesta;

		try {

			respuesta = Response.ok().entity(iServiciosSubCategoriaQueryService.consultarServiciosSubCategoria(query)).build();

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
### 📝 `application/src/main/proto/servicios.proto`

**Size**: 1,684 characters

```text
syntax = "proto3";

option java_multiple_files = true;
option java_package = "ec.com.dinersclub.dddmodules.application.grpc.servicios";
option java_outer_classname = "ServiciosProto";

package servicios;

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

service ServiciosCategoria {
    rpc consultarServiciosCategoria (ServiciosCategoriaRequest) returns (ServiciosCategoriaResponse) {}
}

message ServiciosCategoriaRequest{
    Header dinHeader = 1;
    BodyResquestServiciosCategoria dinBody = 2;
}

message BodyResquestServiciosCategoria {
    string tipoIdentificacion = 1;
    string numeroIdentificacion = 2;
    string codCategoriaServicio = 3;
    string tipoPago = 4;
}

message ServiciosCategoriaResponse {
	Header dinHeader = 1;
	BodyResponseServiciosCategoria dinBody = 2;
	Error dinError = 3;
}

message BodyResponseServiciosCategoria {
	repeated Categorias listaCategorias = 1;
}

message Categorias {
    string codigoCategoria = 1;
    string descripcionCategoria = 2;
    string descripcionLargaCategoria = 3;
    string linkImagen = 4;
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

**Size**: 943 characters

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

mp.openapi.extensions.smallrye.info.title=API msd-pro-pag-servcategoria-consulta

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

**Size**: 2,334 characters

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

mp.openapi.extensions.smallrye.info.title=API msd-pro-pag-servcategoria-consulta
%dev.mp.openapi.extensions.smallrye.info.title=API msd-pro-pag-servcategoria-consulta Dev
%test.mp.openapi.extensions.smallrye.info.title=API msd-pro-pag-servcategoria-consulta Test

mp.openapi.extensions.smallrye.info.version=1.0.0
mp.openapi.extensions.smallrye.info.description=Just an example service
mp.openapi.extensions.smallrye.info.termsOfService=http://swagger.io/terms/
mp.openapi.extensions.smallrye.info.contact.email=apiteam@swagger.io
mp.openapi.extensions.smallrye.info.license.name=Apache 2.0
mp.openapi.extensions.smallrye.info.license.url=http://www.apache.org/licenses/LICENSE-2.0.html

#local otel collector end point
quarkus.opentelemetry.tracer.exporter.otlp.endpoint=http://otel-collector.dinersclub-opentelemetry.svc.cluster.local:4317

# OTel Resource Attributes
quarkus.opentelemetry.tracer.resource-attributes=service.namespace=diners-digital,service.name=msd-pro-pag-servcategoria-consulta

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
### 📝 `azure-pipelines.yml`

**Size**: 455 characters

```yaml
trigger:
- develop
- calidad
- gsf
- prod
pool:
  name: runnerProd-2
resources:
  repositories:
  - repository: templates
    ref: refs/heads/main
    endpoint: azure-repo-consume
    type: git
    name: Arquitectura%20de%20Desarrollo%20y%20Ciclo%20de%20Software/cicd-templates
extends:
  template: microservicios/main-pipeline-backend.yml@templates
  parameters:
    buildTypeMS: native
    buildImage: quay.io/quarkus/centos-quarkus-maven:21.3.2-java11

```

---

File ends here
File starts here
### 📝 `domain/pom.xml`

**Size**: 592 characters

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
  <modelVersion>4.0.0</modelVersion>
  <groupId>ec.com.dinersclub.dddmodules.domain</groupId>
  <artifactId>domain</artifactId>
  
  <packaging>jar</packaging>
  
  <parent>
    <groupId>ec.com.dinersclub.dddmodules</groupId>
    <artifactId>msd-pro-pag-servcategoria-consulta</artifactId>
    <version>0.0.0</version>
    <relativePath>../pom.xml</relativePath>
  </parent>

</project>
```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservcat/model/Categorias.java`

**Size**: 2,127 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservcat.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Categorias implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -610053629444432511L;
	
	private String codigoCategoria;
	private String descripcionCategoria;
	private String descripcionLargaCategoria;
	private String linkImagen;

	/**
	 * @param codigoCategoria
	 * @param descripcionCategoria
	 * @param descripcionLargaCategoria
	 * @param linkImagen
	 */
	public Categorias(String codigoCategoria, String descripcionCategoria, String descripcionLargaCategoria,
			String linkImagen) {
		super();
		this.codigoCategoria = codigoCategoria;
		this.descripcionCategoria = descripcionCategoria;
		this.descripcionLargaCategoria = descripcionLargaCategoria;
		this.linkImagen = linkImagen;
	}

	/**
	 * @return the codigoCategoria
	 */
	public String getCodigoCategoria() {
		return codigoCategoria;
	}

	/**
	 * @param codigoCategoria the codigoCategoria to set
	 */
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}

	/**
	 * @return the descripcionCategoria
	 */
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}

	/**
	 * @param descripcionCategoria the descripcionCategoria to set
	 */
	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}

	/**
	 * @return the descripcionLargaCategoria
	 */
	public String getDescripcionLargaCategoria() {
		return descripcionLargaCategoria;
	}

	/**
	 * @param descripcionLargaCategoria the descripcionLargaCategoria to set
	 */
	public void setDescripcionLargaCategoria(String descripcionLargaCategoria) {
		this.descripcionLargaCategoria = descripcionLargaCategoria;
	}

	/**
	 * @return the linkImagen
	 */
	public String getLinkImagen() {
		return linkImagen;
	}

	/**
	 * @param linkImagen the linkImagen to set
	 */
	public void setLinkImagen(String linkImagen) {
		this.linkImagen = linkImagen;
	}

}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservcat/model/DinBodyRequestServiciosCategoria.java`

**Size**: 3,636 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservcat.model;

import java.io.Serializable;

import javax.validation.GroupSequence;

import ec.com.dinersclub.validador.anotacion.ExpresionValidator;
import ec.com.dinersclub.validador.anotacion.LongitudValidator;
import ec.com.dinersclub.validador.anotacion.NotNullValidator;
import ec.com.dinersclub.validador.order.Level1;
import ec.com.dinersclub.validador.order.Level2;
import ec.com.dinersclub.validador.order.Level3;
import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
@GroupSequence({ DinBodyRequestServiciosCategoria.class, Level1.class, Level2.class, Level3.class })
public class DinBodyRequestServiciosCategoria implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -4607622416021911955L;

	@NotNullValidator(message = "El valor de tipoIdentificacion es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de tipoIdentificacion es mayor a uno.", code = "0003", longitud = 1, groups = Level2.class)
	@ExpresionValidator(message = "El valor de tipoIdentificacion debe ser solo números enteros", code = "0004", expresion = "[0-9]+", regex = false, groups = Level3.class)
	private String tipoIdentificacion;

	@NotNullValidator(message = "El valor de numeroIdentificacion es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de numeroIdentificacion es mayor a quince.", code = "0003", longitud = 15, groups = Level2.class)
	private String numeroIdentificacion;

	//@LongitudValidator(message = "La longitud del valor de codCategoriaServicio es mayor a uno.", code = "0003", longitud = 1, groups = Level2.class)
	//@ExpresionValidator(message = "El valor de codCategoriaServicio debe ser solo números enteros", code = "0004", expresion = "[0-9]+", regex = false, groups = Level3.class)
	private String codCategoriaServicio;

	//@LongitudValidator(message = "La longitud del valor de tipoPago es mayor a uno.", code = "0003", longitud = 1, groups = Level2.class)
	//@ExpresionValidator(message = "El valor de tipoPago debe ser letras mayúsculas", code = "0004", expresion = "^[A-Z]+$|^$", regex = false, groups = Level3.class)
	private String tipoPago;
	private String tipoPantalla;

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
	 * @return the codCategoriaServicio
	 */
	public String getCodCategoriaServicio() {
		return codCategoriaServicio;
	}

	/**
	 * @param codCategoriaServicio the codCategoriaServicio to set
	 */
	public void setCodCategoriaServicio(String codCategoriaServicio) {
		this.codCategoriaServicio = codCategoriaServicio;
	}

	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}

	public String getTipoPantalla() {
		return tipoPantalla;
	}

	public void setTipoPantalla(String tipoPantalla) {
		this.tipoPantalla = tipoPantalla;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservcat/model/DinBodyResponseServiciosCategoria.java`

**Size**: 710 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservcat.model;

import java.io.Serializable;
import java.util.List;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseServiciosCategoria implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -7656314408033476202L;
	
	private List<Categorias> listaCategorias;

	/**
	 * @return the listaCategorias
	 */
	public List<Categorias> getListaCategorias() {
		return listaCategorias;
	}

	/**
	 * @param listaCategorias the listaCategorias to set
	 */
	public void setListaCategorias(List<Categorias> listaCategorias) {
		this.listaCategorias = listaCategorias;
	}

}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservcatfil/model/DinBodyRequestServiciosCategoria.java`

**Size**: 3,817 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model;

import ec.com.dinersclub.validador.anotacion.ExpresionValidator;
import ec.com.dinersclub.validador.anotacion.LongitudValidator;
import ec.com.dinersclub.validador.anotacion.NotNullValidator;
import ec.com.dinersclub.validador.order.Level1;
import ec.com.dinersclub.validador.order.Level2;
import ec.com.dinersclub.validador.order.Level3;
import io.quarkus.runtime.annotations.RegisterForReflection;

import javax.validation.GroupSequence;
import java.io.Serializable;

@RegisterForReflection
@GroupSequence({ DinBodyRequestServiciosCategoria.class, Level1.class, Level2.class, Level3.class })
public class DinBodyRequestServiciosCategoria implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -5494035051220958460L;

	@NotNullValidator(message = "El valor de tipoIdentificacion es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de tipoIdentificacion es mayor a uno.", code = "0003", longitud = 1, groups = Level2.class)
	@ExpresionValidator(message = "El valor de tipoIdentificacion debe ser solo números enteros", code = "0004", expresion = "[0-9]+", regex = false, groups = Level3.class)
	private String tipoIdentificacion;

	@NotNullValidator(message = "El valor de numeroIdentificacion es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de numeroIdentificacion es mayor a quince.", code = "0003", longitud = 15, groups = Level2.class)
	private String numeroIdentificacion;

	@NotNullValidator(message = "El valor de codCategoriaServicio es requerido.", code = "0002", groups = Level1.class)
	private String codCategoriaServicio;

	@NotNullValidator(message = "El valor de valorFiltro es requerido.", code = "0002", groups = Level1.class)
	private String valorFiltro;

	@NotNullValidator(message = "El valor de tipoPago es requerido.", code = "0002", groups = Level1.class)
	private String tipoPago;

	@NotNullValidator(message = "El valor de tipoBusqueda es requerido.", code = "0002", groups = Level1.class)
	private String tipoBusqueda;

	private String tipoPantalla;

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
	 * @return the codCategoriaServicio
	 */
	public String getCodCategoriaServicio() {
		return codCategoriaServicio;
	}

	/**
	 * @param codCategoriaServicio the codCategoriaServicio to set
	 */
	public void setCodCategoriaServicio(String codCategoriaServicio) {
		this.codCategoriaServicio = codCategoriaServicio;
	}

	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}

	public String getValorFiltro() {
		return valorFiltro;
	}

	public void setValorFiltro(String valorFiltro) {
		this.valorFiltro = valorFiltro;
	}

	public String getTipoBusqueda() {
		return tipoBusqueda;
	}

	public void setTipoBusqueda(String tipoBusqueda) {
		this.tipoBusqueda = tipoBusqueda;
	}

	public String getTipoPantalla() {
		return tipoPantalla;
	}

	public void setTipoPantalla(String tipoPantalla) {
		this.tipoPantalla = tipoPantalla;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservcatfil/model/DinBodyResponseServiciosCategoria.java`

**Size**: 691 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model;

import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;
import java.util.List;

@RegisterForReflection
public class DinBodyResponseServiciosCategoria implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -8630254669964781123L;
	
	private List<Empresas> listaEmpresas;

	/**
	 * @return the listaCategorias
	 */
	public List<Empresas> getListaEmpresas() {
		return listaEmpresas;
	}

	/**
	 * @param listaEmpresas the listaCategorias to set
	 */
	public void setListaEmpresas(List<Empresas> listaEmpresas) {
		this.listaEmpresas = listaEmpresas;
	}

}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservcatfil/model/Empresas.java`

**Size**: 2,691 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model;

import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;
import java.util.List;

@RegisterForReflection
public class Empresas implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 4413575202841185893L;
	
	private String codigoCategoria;
	private String descripcionCategoria;
	private String codigoComercio;
	private String rucComercio;
	private String codigoComercioBanred;
	private String nombreComercio;
	private Boolean indicadorPintarEmpresas;
	private List<Servicios> listaServicios;


	public Empresas(String codigoCategoria, String descripcionCategoria, String codigoComercio, String rucComercio, String codigoComercioBanred, String nombreComercio,Boolean indicadorPintarEmpresas, List<Servicios> listaServicios) {
		this.codigoCategoria = codigoCategoria;
		this.descripcionCategoria = descripcionCategoria;
		this.codigoComercio = codigoComercio;
		this.rucComercio = rucComercio;
		this.codigoComercioBanred = codigoComercioBanred;
		this.nombreComercio = nombreComercio;
		this.indicadorPintarEmpresas = indicadorPintarEmpresas;
		this.listaServicios = listaServicios;
	}

	public String getCodigoCategoria() {
		return codigoCategoria;
	}
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}
	
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}

	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}
	
	public String getCodigoComercio() {
		return codigoComercio;
	}

	public void setCodigoComercio(String codigoComercio) {
		this.codigoComercio = codigoComercio;
	}
	
	public String getRucComercio() {
		return rucComercio;
	}

	public void setRucComercio(String rucComercio) {
		this.rucComercio = rucComercio;
	}
	
	public String getCodigoComercioBanred() {
		return codigoComercioBanred;
	}

	public void setCodigoComercioBanred(String codigoComercioBanred) {
		this.codigoComercioBanred = codigoComercioBanred;
	}
	
	public String getNombreComercio() {
		return nombreComercio;
	}

	public void setNombreComercio(String nombreComercio) {
		this.nombreComercio = nombreComercio;
	}
	
	public Boolean getIndicadorPintarEmpresas() {
		return indicadorPintarEmpresas;
	}

	public void setIndicadorPintarEmpresas(Boolean indicadorPintarEmpresas) {
		this.indicadorPintarEmpresas = indicadorPintarEmpresas;
	}

	public List<Servicios> getListaServicios() {
		return listaServicios;
	}

	public void setListaServicios(List<Servicios> listaServicios) {
		this.listaServicios = listaServicios;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservcatfil/model/Servicios.java`

**Size**: 1,604 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model;

import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;

@RegisterForReflection
public class Servicios implements Serializable {

	/**
	 *
	 */
	private static final long serialVersionUID = -9160431102098765940L;

	private String codigoServicio;
	private String codigoServicioBanred;
	private String descripcionServicio;
	private Boolean indicadorPintarServicios;

	public Servicios(String codigoServicio, String codigoServicioBanred, String descripcionServicio, Boolean indicadorPintarServicios) {
		this.codigoServicio = codigoServicio;
		this.codigoServicioBanred = codigoServicioBanred;
		this.descripcionServicio = descripcionServicio;
		this.indicadorPintarServicios = indicadorPintarServicios;
	}

	public String getCodigoServicio() {
		return codigoServicio;
	}

	public void setCodigoServicio(String codigoServicio) {
		this.codigoServicio = codigoServicio;
	}

	public String getCodigoServicioBanred() {
		return codigoServicioBanred;
	}

	public void setCodigoServicioBanred(String codigoServicioBanred) {
		this.codigoServicioBanred = codigoServicioBanred;
	}
	
	public String getDescripcionServicio() {
		return descripcionServicio;
	}

	public void setDescripcionServicio(String descripcionServicio) {
		this.descripcionServicio = descripcionServicio;
	}
	public Boolean getIndicadorPintarServicios() {
		return indicadorPintarServicios;
	}

	public void setIndicadorPintarServicios(Boolean indicadorPintarServicios) {
		this.indicadorPintarServicios = indicadorPintarServicios;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservest/model/Comercios.java`

**Size**: 2,790 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservest.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Comercios implements Serializable {
	
	/**
	 * 
	 */
	private static final long serialVersionUID = 1883297670924790776L;
	
	private String rucComercio;
	private String codigoComercio;
	private String codigoComercioBanred;
	private String nombreComercio;
	private String descripcionComercio;
	private String codigoCategoria;
	private String descripcionCategoria;
	private String urlImagen;
	private String tipoPago;

	

	public Comercios(String rucComercio, String codigoComercio, String codigoComercioBanred, String nombreComercio,
			String descripcionComercio, String codigoCategoria,String descripcionCategoria, String urlImagen, String tipoPago) {
		super();
		this.rucComercio = rucComercio;
		this.codigoComercio = codigoComercio;
		this.codigoComercioBanred = codigoComercioBanred;
		this.nombreComercio = nombreComercio;
		this.descripcionComercio = descripcionComercio;
		this.codigoCategoria = codigoCategoria;
		this.descripcionCategoria = descripcionCategoria;
		this.urlImagen = urlImagen;
		this.tipoPago = tipoPago;

	}



	public String getRucComercio() {
		return rucComercio;
	}



	public void setRucComercio(String rucComercio) {
		this.rucComercio = rucComercio;
	}



	public String getCodigoComercio() {
		return codigoComercio;
	}



	public void setCodigoComercio(String codigoComercio) {
		this.codigoComercio = codigoComercio;
	}



	public String getCodigoComercioBanred() {
		return codigoComercioBanred;
	}



	public void setCodigoComercioBanred(String codigoComercioBanred) {
		this.codigoComercioBanred = codigoComercioBanred;
	}



	public String getNombreComercio() {
		return nombreComercio;
	}



	public void setNombreComercio(String nombreComercio) {
		this.nombreComercio = nombreComercio;
	}



	public String getDescripcionComercio() {
		return descripcionComercio;
	}



	public void setDescripcionComercio(String descripcionComercio) {
		this.descripcionComercio = descripcionComercio;
	}



	public String getCodigoCategoria() {
		return codigoCategoria;
	}



	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}



	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}



	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}



	public String getUrlImagen() {
		return urlImagen;
	}



	public void setUrlImagen(String urlImagen) {
		this.urlImagen = urlImagen;
	}



	public String getTipoPago() {
		return tipoPago;
	}



	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}


	
}
```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservest/model/DinBodyRequestServiciosEstablecimiento.java`

**Size**: 4,681 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservest.model;

import java.io.Serializable;

import javax.validation.GroupSequence;

import ec.com.dinersclub.validador.anotacion.ExpresionValidator;
import ec.com.dinersclub.validador.anotacion.LongitudValidator;
import ec.com.dinersclub.validador.anotacion.NotNullValidator;
import ec.com.dinersclub.validador.order.Level1;
import ec.com.dinersclub.validador.order.Level2;
import ec.com.dinersclub.validador.order.Level3;
import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
@GroupSequence({ DinBodyRequestServiciosEstablecimiento.class, Level1.class, Level2.class, Level3.class })
public class DinBodyRequestServiciosEstablecimiento implements Serializable {
	

	/**
	 * 
	 */
	private static final long serialVersionUID = 3898426623230572314L;
	
	@NotNullValidator(message = "El valor de tipoIdentificacion es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de tipoIdentificacion es mayor a uno.", code = "0003", longitud = 1, groups = Level2.class)
	@ExpresionValidator(message = "El valor de tipoIdentificacion debe ser solo números enteros", code = "0004", expresion = "[0-9]+", regex = false, groups = Level3.class)
	private String tipoIdentificacion;

	@NotNullValidator(message = "El valor de numeroIdentificacion es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de numeroIdentificacion es mayor a quince.", code = "0003", longitud = 15, groups = Level2.class)
	private String numeroIdentificacion;

	private String codigoCategoria;
	private String descripcionCategoria;
	private String nombreServicio;
	private String tipoPantalla;
	

	@NotNullValidator(message = "El valor de tipoPago es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de tipoPago es mayor a uno.", code = "0003", longitud = 1, groups = Level2.class)
	@ExpresionValidator(message = "El valor de tipoPago debe ser solo letras mayúsculas", code = "0004", expresion = "[A-Z]+", regex = false, groups = Level3.class)
	private String tipoPago;
	
	@LongitudValidator(message = "La longitud del valor de codFuncionalidad es mayor a 3.", code = "0003", longitud = 3, groups = Level2.class)
	@ExpresionValidator(message = "El valor de codFuncionalidad debe ser solo letras mayúsculas", code = "0004", expresion = "^[A-Z]+$|^$", regex = false, groups = Level3.class)
	private String codFuncionalidad;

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
	 * @return the nombreServicio
	 */
	public String getNombreServicio() {
		return nombreServicio;
	}

	/**
	 * @param nombreServicio the nombreServicio to set
	 */
	public void setNombreServicio(String nombreServicio) {
		this.nombreServicio = nombreServicio;
	}

	/**
	 * @return the codigoCategoria
	 */
	public String getCodigoCategoria() {
		return codigoCategoria;
	}

	/**
	 * @param codigoCategoria the codigoCategoria to set
	 */
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}

	/**
	 * @return the descripcionCategoria
	 */
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}

	/**
	 * @param descripcionCategoria the descripcionCategoria to set
	 */
	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}

	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}

	/**
	 * @return the codFuncionalidad
	 */
	public String getCodFuncionalidad() {
		return codFuncionalidad;
	}

	/**
	 * @param codFuncionalidad the codFuncionalidad to set
	 */
	public void setCodFuncionalidad(String codFuncionalidad) {
		this.codFuncionalidad = codFuncionalidad;
	}

	public String getTipoPantalla() {
		return tipoPantalla;
	}

	public void setTipoPantalla(String tipoPantalla) {
		this.tipoPantalla = tipoPantalla;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservest/model/DinBodyResponseServiciosEstablecimiento.java`

**Size**: 702 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservest.model;

import java.io.Serializable;
import java.util.List;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseServiciosEstablecimiento implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 4482396414368253876L;
	
	private List<Comercios> listaComercios;

	/**
	 * @return the listaComercios
	 */
	public List<Comercios> getListaComercios() {
		return listaComercios;
	}

	/**
	 * @param listaComercios the listaComercios to set
	 */
	public void setListaComercios(List<Comercios> listaComercios) {
		this.listaComercios = listaComercios;
	}

}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservsubcat/model/DinBodyRequestServiciosSubCategoria.java`

**Size**: 6,028 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model;

import java.io.Serializable;

import javax.validation.GroupSequence;

import ec.com.dinersclub.validador.anotacion.ExpresionValidator;
import ec.com.dinersclub.validador.anotacion.LongitudValidator;
import ec.com.dinersclub.validador.anotacion.NotNullValidator;
import ec.com.dinersclub.validador.order.Level1;
import ec.com.dinersclub.validador.order.Level2;
import ec.com.dinersclub.validador.order.Level3;
import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
@GroupSequence({ DinBodyRequestServiciosSubCategoria.class, Level1.class, Level2.class, Level3.class })
public class DinBodyRequestServiciosSubCategoria implements Serializable {
	

	/**
	 * 
	 */
	private static final long serialVersionUID = 2261344787154021592L;

	@NotNullValidator(message = "El valor de tipoIdentificacion es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de tipoIdentificacion es mayor a uno.", code = "0003", longitud = 1, groups = Level2.class)
	@ExpresionValidator(message = "El valor de tipoIdentificacion debe ser solo números enteros", code = "0004", expresion = "[0-9]+", regex = false, groups = Level3.class)
	private String tipoIdentificacion;

	@NotNullValidator(message = "El valor de numeroIdentificacion es requerido.", code = "0002", groups = Level1.class)
	@LongitudValidator(message = "La longitud del valor de numeroIdentificacion es mayor a quince.", code = "0003", longitud = 15, groups = Level2.class)
	private String numeroIdentificacion;
	
	@NotNullValidator(message = "El valor de codigoCategoria es requerido.", code = "0002", groups = Level1.class)
	private String codigoCategoria;
	
	@NotNullValidator(message = "El valor de descripcionCategoria es requerido.", code = "0002", groups = Level1.class)
	private String descripcionCategoria;
	
	@NotNullValidator(message = "El valor de codigoComercio es requerido.", code = "0002", groups = Level1.class)
	private String codigoComercio;
	
	@NotNullValidator(message = "El valor de codigoComercioBanred es requerido.", code = "0002", groups = Level1.class)
	private String codigoComercioBanred;
	
	@NotNullValidator(message = "El valor de descripcionComercio es requerido.", code = "0002", groups = Level1.class)
	private String descripcionComercio;
	
	@NotNullValidator(message = "El valor de nombreComercio es requerido.", code = "0002", groups = Level1.class)
	private String nombreComercio;
	
	@NotNullValidator(message = "El valor de rucComercio es requerido.", code = "0002", groups = Level1.class)
	private String rucComercio;
	
	@LongitudValidator(message = "La longitud del valor de tipoPago es mayor a uno.", code = "0003", longitud = 1, groups = Level2.class)
	@ExpresionValidator(message = "El valor de tipoPago debe ser solo letras mayúsculas", code = "0004", expresion = "^[A-Z]+$|^$", regex = false, groups = Level3.class)
	private String tipoPago;

	private String tipoPantalla;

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
	 * @return the codigoCategoria
	 */
	public String getCodigoCategoria() {
		return codigoCategoria;
	}

	/**
	 * @param codigoCategoria the codigoCategoria to set
	 */
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}

	/**
	 * @return the descripcionCategoria
	 */
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}

	/**
	 * @param descripcionCategoria the descripcionCategoria to set
	 */
	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}

	/**
	 * @return the codigoComercio
	 */
	public String getCodigoComercio() {
		return codigoComercio;
	}

	/**
	 * @param codigoComercio the codigoComercio to set
	 */
	public void setCodigoComercio(String codigoComercio) {
		this.codigoComercio = codigoComercio;
	}
	
	/**
	 * @return the codigoComercioBanred
	 */
	public String getcodigoComercioBanred() {
		return codigoComercioBanred;
	}

	/**
	 * @param codigoComercioBanred the codigoComercioBanred to set
	 */
	public void setcodigoComercioBanred(String codigoComercioBanred) {
		this.codigoComercioBanred = codigoComercioBanred;
	}

	/**
	 * @return the descripcionComercio
	 */
	public String getdescripcionComercio() {
		return descripcionComercio;
	}

	/**
	 * @param descripcionComercio the descripcionComercio to set
	 */
	public void setdescripcionComercio(String descripcionComercio) {
		this.descripcionComercio = descripcionComercio;
	}

	/**
	 * @return the nombreComercio
	 */
	public String getNombreComercio() {
		return nombreComercio;
	}

	/**
	 * @param nombreComercio the nombreComercio to set
	 */
	public void setNombreComercio(String nombreComercio) {
		this.nombreComercio = nombreComercio;
	}

	/**
	 * @return the rucComercio
	 */
	public String getRucComercio() {
		return rucComercio;
	}

	/**
	 * @param rucComercio the rucComercio to set
	 */
	public void setRucComercio(String rucComercio) {
		this.rucComercio = rucComercio;
	}

	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}

	public String getTipoPantalla() {
		return tipoPantalla;
	}

	public void setTipoPantalla(String tipoPantalla) {
		this.tipoPantalla = tipoPantalla;
	}
}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservsubcat/model/DinBodyResponseServiciosSubCategoria.java`

**Size**: 703 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model;

import java.io.Serializable;
import java.util.List;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyResponseServiciosSubCategoria implements Serializable {
	
	/**
	 * 
	 */
	private static final long serialVersionUID = -5289691063775916166L;
	
	private List<Servicios> listaServicios;

	/**
	 * @return the listaServicios
	 */
	public List<Servicios> getListaServicios() {
		return listaServicios;
	}

	/**
	 * @param listaServicios the listaComercios to set
	 */
	public void setListaServicios(List<Servicios> listaServicios) {
		this.listaServicios = listaServicios;
	}

}
```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservsubcat/model/Marcas.java`

**Size**: 1,479 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model;

import java.io.Serializable;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Marcas implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -7663592175835440392L;
	
	private String codigoEntidad;
	private String codigoMarca;
	private String esCuentaDiners;
	
	/**
	 * @param codigoEntidad
	 * @param codigoMarca
	 * @param esCuentaDiners
	 */
	public Marcas(String codigoEntidad, String codigoMarca, String esCuentaDiners) {
		super();
		this.codigoEntidad = codigoEntidad;
		this.codigoMarca = codigoMarca;
		this.esCuentaDiners = esCuentaDiners;
	}

	/**
	 * @return the codigoEntidad
	 */
	public String getCodigoEntidad() {
		return codigoEntidad;
	}

	/**
	 * @param codigoEntidad the codigoEntidad to set
	 */
	public void setCodigoEntidad(String codigoEntidad) {
		this.codigoEntidad = codigoEntidad;
	}

	/**
	 * @return the codigoMarca
	 */
	public String getCodigoMarca() {
		return codigoMarca;
	}

	/**
	 * @param codigoMarca the codigoMarca to set
	 */
	public void setCodigoMarca(String codigoMarca) {
		this.codigoMarca = codigoMarca;
	}

	/**
	 * @return the esCuentaDiners
	 */
	public String getEsCuentaDiners() {
		return esCuentaDiners;
	}

	/**
	 * @param esCuentaDiners the esCuentaDiners to set
	 */
	public void setEsCuentaDiners(String esCuentaDiners) {
		this.esCuentaDiners = esCuentaDiners;
	}

}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/consultaservsubcat/model/Servicios.java`

**Size**: 3,613 characters

```java
package ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model;

import java.io.Serializable;
import java.util.List;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Servicios implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -2809630765134704291L;
	
	private String codigoServicio;
	private String codigoServicioBanred;
	private String descripcionServicio;
	private String idFormulario;
	private String urlImagen;
	private String tipoPago;
	private String fechaDiaHabil;
	private String horaMaximaCargarArchivo;
	private List<Marcas> listaMarcas;
	
	/**
	 * @param idServicio
	 * @param nombreServicio
	 * @param idFormulario
	 * @param urlImagen
	 * @param tipoPago
	 * @param fechaDiaHabil
	 * @param horaMaximaCargarArchivo
	 * @param listaMarcas
	 */
	public Servicios(String codigoServicio , String codigoServicioBanred, String descripcionServicio, String idFormulario, String urlImagen,
			String tipoPago, String fechaDiaHabil, String horaMaximaCargarArchivo, List<Marcas> listaMarcas) {
		super();
		this.codigoServicio = codigoServicio;
		this.codigoServicioBanred = codigoServicioBanred;
		this.descripcionServicio = descripcionServicio;
		this.idFormulario = idFormulario;
		this.urlImagen = urlImagen;
		this.tipoPago = tipoPago;
		this.fechaDiaHabil = fechaDiaHabil;
		this.horaMaximaCargarArchivo = horaMaximaCargarArchivo;
		this.listaMarcas = listaMarcas;
	}

	


	/**
	 * @return the idFormulario
	 */
	public String getIdFormulario() {
		return idFormulario;
	}

	/**
	 * @param idFormulario the idFormulario to set
	 */
	public void setIdFormulario(String idFormulario) {
		this.idFormulario = idFormulario;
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
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}

	/**
	 * @return the fechaDiaHabil
	 */
	public String getFechaDiaHabil() {
		return fechaDiaHabil;
	}

	/**
	 * @param fechaDiaHabil the fechaDiaHabil to set
	 */
	public void setFechaDiaHabil(String fechaDiaHabil) {
		this.fechaDiaHabil = fechaDiaHabil;
	}

	/**
	 * @return the horaMaximaCargarArchivo
	 */
	public String getHoraMaximaCargarArchivo() {
		return horaMaximaCargarArchivo;
	}

	/**
	 * @param horaMaximaCargarArchivo the horaMaximaCargarArchivo to set
	 */
	public void setHoraMaximaCargarArchivo(String horaMaximaCargarArchivo) {
		this.horaMaximaCargarArchivo = horaMaximaCargarArchivo;
	}

	/**
	 * @return the listaMarcas
	 */
	public List<Marcas> getListaMarcas() {
		return listaMarcas;
	}

	/**
	 * @param listaMarcas the listaMarcas to set
	 */
	public void setListaMarcas(List<Marcas> listaMarcas) {
		this.listaMarcas = listaMarcas;
	}




	public String getCodigoServicio() {
		return codigoServicio;
	}




	public void setCodigoServicio(String codigoServicio) {
		this.codigoServicio = codigoServicio;
	}




	public String getCodigoServicioBanred() {
		return codigoServicioBanred;
	}




	public void setCodigoServicioBanred(String codigoServicioBanred) {
		this.codigoServicioBanred = codigoServicioBanred;
	}




	public String getDescripcionServicio() {
		return descripcionServicio;
	}




	public void setDescripcionServicio(String descripcionServicio) {
		this.descripcionServicio = descripcionServicio;
	}

}

```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/repository/IServiciosCategoriaFiltroRepository.java`

**Size**: 657 characters

```java
package ec.com.dinersclub.dddmodules.domain.repository;

import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface IServiciosCategoriaFiltroRepository {
	
	ResponseMs<DinBodyResponseServiciosCategoria> consultarServiciosCategoria(
			RequestMs<DinBodyRequestServiciosCategoria> command) throws AbstractMsExcepcion, IllegalAccessException;
	
}
```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/repository/IServiciosCategoriaRepository.java`

**Size**: 645 characters

```java
package ec.com.dinersclub.dddmodules.domain.repository;

import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface IServiciosCategoriaRepository {
	
	ResponseMs<DinBodyResponseServiciosCategoria> consultarServiciosCategoria(
			RequestMs<DinBodyRequestServiciosCategoria> command) throws AbstractMsExcepcion, IllegalAccessException;
	
}
```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/repository/IServiciosEstablecimientoRepository.java`

**Size**: 682 characters

```java
package ec.com.dinersclub.dddmodules.domain.repository;

import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyRequestServiciosEstablecimiento;
import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyResponseServiciosEstablecimiento;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface IServiciosEstablecimientoRepository {
	
	ResponseMs<DinBodyResponseServiciosEstablecimiento> consultarServiciosEstablecimiento(
			RequestMs<DinBodyRequestServiciosEstablecimiento> command) throws AbstractMsExcepcion, IllegalAccessException;
	
} 
```

---

File ends here
File starts here
### 📝 `domain/src/main/java/ec/com/dinersclub/dddmodules/domain/repository/IServiciosSubCategoriaRepository.java`

**Size**: 670 characters

```java
package ec.com.dinersclub.dddmodules.domain.repository;

import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyRequestServiciosSubCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyResponseServiciosSubCategoria;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

public interface IServiciosSubCategoriaRepository {
	
	ResponseMs<DinBodyResponseServiciosSubCategoria> consultarServiciosSubCategoria(
			RequestMs<DinBodyRequestServiciosSubCategoria> command) throws AbstractMsExcepcion, IllegalAccessException;
	
} 
```

---

File ends here
File starts here
### 📝 `infrastructure/pom.xml`

**Size**: 801 characters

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
		<artifactId>msd-pro-pag-servcategoria-consulta</artifactId>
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
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcat/model/Afcrm117Entrada.java`

**Size**: 2,471 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Afcrm117Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 8199647496228812737L;
	private String tipoIdentificacion;
	private String numeroIdentificacion;
	private String codCategoriaServicio;
	private String tipoPago;
	private String canal;
	private String portal;
	private String tipoPantalla;

	/**
	 * @return the tipoIdentificacion
	 */
	public String getTipoIdentificacion() {
		return tipoIdentificacion;
	}

	/**
	 * @param tipoIdentificacion the tipoIdentificacion to set
	 */
	@JsonSetter("P0TIID")
	public void setTipoIdentificacion(String tipoIdentificacion) {
		this.tipoIdentificacion = tipoIdentificacion;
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
	@JsonSetter("P0NUDO")
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}

	/**
	 * @return the codCategoriaServicio
	 */
	public String getCodCategoriaServicio() {
		return codCategoriaServicio;
	}

	/**
	 * @param codCategoriaServicio the codCategoriaServicio to set
	 */
	@JsonSetter("P0CATG")
	public void setCodCategoriaServicio(String codCategoriaServicio) {
		this.codCategoriaServicio = codCategoriaServicio;
	}

	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	@JsonSetter("P0TIPA")
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}
	
	/**
	 * @return the canal
	 */
	public String getCanal() {
		return canal;
	}
	
	/**
	 * @param portal the portal to set
	 */
	@JsonSetter("P0CANA")
	public void setCanal(String canal) {
		this.canal = canal;
	}
	
	/**
	 * @return the portal
	 */
	public String getPortal() {
		return portal;
	}

	/**
	 * @param portal the portal to set
	 */
	@JsonSetter("P0PORT")
	public void setPortal(String portal) {
		this.portal = portal;
	}

	public String getTipoPantalla() {
		return tipoPantalla;
	}

	@JsonSetter("P0TINV")
	public void setTipoPantalla(String tipoPantalla) {
		this.tipoPantalla = tipoPantalla;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcat/model/Afcrm117Salida.java`

**Size**: 1,848 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Afcrm117Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 5682274018110055229L;
	private List<CategoriasSalida> listaCategorias;
	private String codigoError;
	private String mensajeError;
	private String fecha;
	private String hora;
	
	/**
	 * @return the listaCategorias
	 */
	public List<CategoriasSalida> getListaCategorias() {
		return listaCategorias;
	}

	/**
	 * @param listaCategorias the listaCategorias to set
	 */
	@JsonSetter("WWLIST")
	public void setListaCategorias(List<CategoriasSalida> listaCategorias) {
		this.listaCategorias = listaCategorias;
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
	@JsonSetter("P0COER")
	public void setCodigoError(String codigoError) {
		this.codigoError = codigoError;
	}

	/**
	 * @return the mensajeError
	 */
	public String getMensajeError() {
		return mensajeError;
	}

	/**
	 * @param mensajeError the mensajeError to set
	 */
	@JsonSetter("P0DEER")
	public void setMensajeError(String mensajeError) {
		this.mensajeError = mensajeError;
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
	@JsonSetter("P0FECH")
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
	@JsonSetter("P0HORA")
	public void setHora(String hora) {
		this.hora = hora;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcat/model/CategoriaDatos.java`

**Size**: 1,816 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class CategoriaDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1411826953536879595L;
	private String codigoCategoria;
	private String descripcionCategoria;
	private String descripcionLargaCategoria;
	private String linkImagen;
	
	/**
	 * @return the codigoCategoria
	 */
	public String getCodigoCategoria() {
		return codigoCategoria;
	}
	/**
	 * @param codigoCategoria the codigoCategoria to set
	 */
	@JsonSetter("WECODR")
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}
	/**
	 * @return the descripcionCategoria
	 */
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}
	/**
	 * @param descripcionCategoria the descripcionCategoria to set
	 */
	@JsonSetter("WEDESC")
	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}
	/**
	 * @return the descripcionLargaCategoria
	 */
	public String getDescripcionLargaCategoria() {
		return descripcionLargaCategoria;
	}
	/**
	 * @param descripcionLargaCategoria the descripcionLargaCategoria to set
	 */
	@JsonSetter("WDELAR")
	public void setDescripcionLargaCategoria(String descripcionLargaCategoria) {
		this.descripcionLargaCategoria = descripcionLargaCategoria;
	}
	/**
	 * @return the linkImagen
	 */
	public String getLinkImagen() {
		return linkImagen;
	}
	/**
	 * @param linkImagen the linkImagen to set
	 */
	@JsonSetter("WEURIM")
	public void setLinkImagen(String linkImagen) {
		this.linkImagen = linkImagen;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcat/model/CategoriasSalida.java`

**Size**: 735 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class CategoriasSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 2103279467153147288L;
	private CategoriaDatos categoriaDatos;
	
	/**
	 * @return the categoriaDatos
	 */
	public CategoriaDatos getCategoriaDatos() {
		return categoriaDatos;
	}
	/**
	 * @param categoriaDatos the categoriaDatos to set
	 */
	@JsonSetter("WWLIST")
	public void setCategoriaDatos(CategoriaDatos categoriaDatos) {
		this.categoriaDatos = categoriaDatos;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcat/model/DinBodyAfcrm117Entrada.java`

**Size**: 757 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyAfcrm117Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 4618255407008617680L;
	private Afcrm117Entrada afcrm117Entrada;

	/**
	 * @return the afcrm117Entrada
	 */
	public Afcrm117Entrada getAfcrm117Entrada() {
		return afcrm117Entrada;
	}

	/**
	 * @param afcrm117Entrada the afcrm117Entrada to set
	 */
	@JsonSetter("PRLISTAIN")
	public void setAfcrm117Entrada(Afcrm117Entrada afcrm117Entrada) {
		this.afcrm117Entrada = afcrm117Entrada;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcat/model/DinBodyAfcrm117Salida.java`

**Size**: 743 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyAfcrm117Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 4303994409886721312L;
	private Afcrm117Salida afcrm117Salida;

	/**
	 * @return the afcrm117Salida
	 */
	public Afcrm117Salida getAfcrm117Salida() {
		return afcrm117Salida;
	}

	/**
	 * @param afcrm117Salida the afcrm117Salida to set
	 */
	@JsonSetter("PRLISTAOU")
	public void setAfcrm117Salida(Afcrm117Salida afcrm117Salida) {
		this.afcrm117Salida = afcrm117Salida;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcatfil/model/Afcrm117Entrada.java`

**Size**: 2,675 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcatfil.model;

import com.fasterxml.jackson.annotation.JsonSetter;
import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;

@RegisterForReflection
public class Afcrm117Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 1627795944598915906L;
	private String tipoIdentificacion;
	private String numeroIdentificacion;
	private String codCategoriaServicio;
	private String valorFiltro;
	private String tipoPago;
	private String tipoBusqueda;
	private String canal;
	private String portal;

	/**
	 * @return the tipoIdentificacion
	 */
	public String getTipoIdentificacion() {
		return tipoIdentificacion;
	}

	/**
	 * @param tipoIdentificacion the tipoIdentificacion to set
	 */
	@JsonSetter("P0TIID")
	public void setTipoIdentificacion(String tipoIdentificacion) {
		this.tipoIdentificacion = tipoIdentificacion;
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
	@JsonSetter("P0NUDO")
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}

	/**
	 * @return the codCategoriaServicio
	 */
	public String getCodCategoriaServicio() {
		return codCategoriaServicio;
	}

	/**
	 * @param codCategoriaServicio the codCategoriaServicio to set
	 */
	@JsonSetter("P0CATG")
	public void setCodCategoriaServicio(String codCategoriaServicio) {
		this.codCategoriaServicio = codCategoriaServicio;
	}

	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	@JsonSetter("P0TIPA")
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}
	
	/**
	 * @return the canal
	 */
	public String getCanal() {
		return canal;
	}
	
	/**
	 * @param portal the portal to set
	 */
	@JsonSetter("P0CANA")
	public void setCanal(String canal) {
		this.canal = canal;
	}
	
	/**
	 * @return the portal
	 */
	public String getPortal() {
		return portal;
	}

	/**
	 * @param portal the portal to set
	 */
	@JsonSetter("P0PORT")
	public void setPortal(String portal) {
		this.portal = portal;
	}

	public String getValorFiltro() {
		return valorFiltro;
	}

	@JsonSetter("P0VALFIL")
	public void setValorFiltro(String valorFiltro) {
		this.valorFiltro = valorFiltro;
	}

	public String getTipoBusqueda() {
		return tipoBusqueda;
	}

	@JsonSetter("P0TIBU")
	public void setTipoBusqueda(String tipoBusqueda) {
		this.tipoBusqueda = tipoBusqueda;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcatfil/model/Afcrm117Salida.java`

**Size**: 1,828 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcatfil.model;

import com.fasterxml.jackson.annotation.JsonSetter;
import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;
import java.util.List;

@RegisterForReflection
public class Afcrm117Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 9150846377770786075L;
	private List<EmpresasSalida> listaEmpresas;
	private String codigoError;
	private String mensajeError;
	private String fecha;
	private String hora;
	
	/**
	 * @return the listaCategorias
	 */
	public List<EmpresasSalida> getListaEmpresas() {
		return listaEmpresas;
	}

	/**
	 * @param listaEmpresas the listaCategorias to set
	 */
	@JsonSetter("WWLIST")
	public void setListaEmpresas(List<EmpresasSalida> listaEmpresas) {
		this.listaEmpresas = listaEmpresas;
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
	@JsonSetter("P0COER")
	public void setCodigoError(String codigoError) {
		this.codigoError = codigoError;
	}

	/**
	 * @return the mensajeError
	 */
	public String getMensajeError() {
		return mensajeError;
	}

	/**
	 * @param mensajeError the mensajeError to set
	 */
	@JsonSetter("P0DEER")
	public void setMensajeError(String mensajeError) {
		this.mensajeError = mensajeError;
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
	@JsonSetter("P0FECH")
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
	@JsonSetter("P0HORA")
	public void setHora(String hora) {
		this.hora = hora;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcatfil/model/DinBodyAfcrm117Entrada.java`

**Size**: 759 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcatfil.model;

import com.fasterxml.jackson.annotation.JsonSetter;
import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;

@RegisterForReflection
public class DinBodyAfcrm117Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 5371245520374311763L;
	private Afcrm117Entrada afcrm117Entrada;

	/**
	 * @return the afcrm117Entrada
	 */
	public Afcrm117Entrada getAfcrm117Entrada() {
		return afcrm117Entrada;
	}

	/**
	 * @param afcrm117Entrada the afcrm117Entrada to set
	 */
	@JsonSetter("PRLISTAIN")
	public void setAfcrm117Entrada(Afcrm117Entrada afcrm117Entrada) {
		this.afcrm117Entrada = afcrm117Entrada;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcatfil/model/DinBodyAfcrm117Salida.java`

**Size**: 745 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcatfil.model;

import com.fasterxml.jackson.annotation.JsonSetter;
import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;

@RegisterForReflection
public class DinBodyAfcrm117Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 4829217107720071693L;
	private Afcrm117Salida afcrm117Salida;

	/**
	 * @return the afcrm117Salida
	 */
	public Afcrm117Salida getAfcrm117Salida() {
		return afcrm117Salida;
	}

	/**
	 * @param afcrm117Salida the afcrm117Salida to set
	 */
	@JsonSetter("PRLISTAOU")
	public void setAfcrm117Salida(Afcrm117Salida afcrm117Salida) {
		this.afcrm117Salida = afcrm117Salida;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcatfil/model/EmpresaDatos.java`

**Size**: 1,126 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcatfil.model;

import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;
import java.util.List;

@RegisterForReflection
public class EmpresaDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1132704800690483367L;
	private String nombreEmpresa;
	private String indicadorPintarEmpresas;
	private List<ServiciosSalida> listaServicios;

	public String getNombreEmpresa() {
		return nombreEmpresa;
	}

	//@JsonSetter("WEURIM")
	public void setNombreEmpresa(String nombreEmpresa) {
		this.nombreEmpresa = nombreEmpresa;
	}

	public String getIndicadorPintarEmpresas() {
		return indicadorPintarEmpresas;
	}

	//@JsonSetter("WEURIM")
	public void setIndicadorPintarEmpresas(String indicadorPintarEmpresas) {
		this.indicadorPintarEmpresas = indicadorPintarEmpresas;
	}

	public List<ServiciosSalida> getListaServicios() {
		return listaServicios;
	}

	//@JsonSetter("WWLIST")
	public void setListaServicios(List<ServiciosSalida> listaServicios) {
		this.listaServicios = listaServicios;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcatfil/model/EmpresasSalida.java`

**Size**: 713 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcatfil.model;

import com.fasterxml.jackson.annotation.JsonSetter;
import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;

@RegisterForReflection
public class EmpresasSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 2671122477094808292L;
	private EmpresaDatos empresaDatos;
	
	/**
	 * @return the categoriaDatos
	 */
	public EmpresaDatos getEmpresaDatos() {
		return empresaDatos;
	}
	/**
	 * @param empresaDatos the categoriaDatos to set
	 */
	@JsonSetter("WWLIST")
	public void setEmpresaDatos(EmpresaDatos empresaDatos) {
		this.empresaDatos = empresaDatos;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcatfil/model/ServicioDatos.java`

**Size**: 849 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcatfil.model;

import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;

@RegisterForReflection
public class ServicioDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 8066794721009539367L;
	private String nombreServicio;
	private String indicadorPintarServicios;

	public String getNombreServicio() {
		return nombreServicio;
	}

	//@JsonSetter("WEURIM")
	public void setNombreServicio(String nombreServicio) {
		this.nombreServicio = nombreServicio;
	}

	public String getIndicadorPintarServicios() {
		return indicadorPintarServicios;
	}

	//@JsonSetter("WEURIM")
	public void setIndicadorPintarServicios(String indicadorPintarServicios) {
		this.indicadorPintarServicios = indicadorPintarServicios;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservcatfil/model/ServiciosSalida.java`

**Size**: 572 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservcatfil.model;

import io.quarkus.runtime.annotations.RegisterForReflection;

import java.io.Serializable;

@RegisterForReflection
public class ServiciosSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 3536608631000634327L;
	private ServicioDatos servicioDatos;

	public ServicioDatos getServicioDatos() {
		return servicioDatos;
	}

	//@JsonSetter("WWLIST")
	public void setServicioDatos(ServicioDatos servicioDatos) {
		this.servicioDatos = servicioDatos;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservest/model/Afcrm119Entrada.java`

**Size**: 4,156 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Afcrm119Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -6072797542257263683L;
	
	private String tipoIdentificacion;
	private String numeroIdentificacion;
	private String codigoCategoria;
	private String descripcionCategoria;
	private String nombreServicio;
	private String numeroPaginas;
	private String cantidadRegistros;
	private String tipoPago;
	private String codFuncionalidad;
	private String portal;
	private String tipoPantalla;
	private String canal;

	/**
	 * @return the tipoIdentificacion
	 */
	public String getTipoIdentificacion() {
		return tipoIdentificacion;
	}

	/**
	 * @param tipoIdentificacion the tipoIdentificacion to set
	 */
	@JsonSetter("P0TIID")
	public void setTipoIdentificacion(String tipoIdentificacion) {
		this.tipoIdentificacion = tipoIdentificacion;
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
	@JsonSetter("P0NUID")
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}

	/**
	 * @return the codigoCategoria
	 */
	public String getCodigoCategoria() {
		return codigoCategoria;
	}

	/**
	 * @param codigoCategoria the codigoCategoria to set
	 */
	@JsonSetter("P0COCT")
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}

	/**
	 * @return the descripcionCategoria
	 */
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}

	/**
	 * @param descripcionCategoria the descripcionCategoria to set
	 */
	@JsonSetter("P0DECT")
	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}
	
	/**
	 * @return the descripcionCategoria
	 */
	public String getNombreServicio() {
		return nombreServicio;
	}

	/**
	 * @param nombreServicio the descripcionCategoria to set
	 */
	@JsonSetter("P0NOSE")
	public void setNombreServicio(String nombreServicio) {
		this.nombreServicio = nombreServicio;
	}

	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	@JsonSetter("P0TIPG")
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}

	/**
	 * @return the codFuncionalidad
	 */
	public String getCodFuncionalidad() {
		return codFuncionalidad;
	}

	/**
	 * @param codFuncionalidad the codFuncionalidad to set
	 */
	@JsonSetter("P0COFU")
	public void setCodFuncionalidad(String codFuncionalidad) {
		this.codFuncionalidad = codFuncionalidad;
	}

	/**
	 * @return the portal
	 */
	public String getPortal() {
		return portal;
	}

	/**
	 * @param portal the portal to set
	 */
	@JsonSetter("P0PORT")
	public void setPortal(String portal) {
		this.portal = portal;
	}


	/**
	 * @return the cantidadRegistros
	 */
	public String getCantidadRegistros() {
		return cantidadRegistros;
	}

	/**
	 * @param cantidadRegistros the cantidadRegistros to set
	 */
	@JsonSetter("P0CARG")
	public void setCantidadRegistros(String cantidadRegistros) {
		this.cantidadRegistros = cantidadRegistros;
	}

	/**
	 * @return the numeroPaginas
	 */
	public String getNumeroPaginas() {
		return numeroPaginas;
	}

	/**
	 * @param numeroPaginas the numeroPaginas to set
	 */
	@JsonSetter("P0NUPG")
	public void setNumeroPaginas(String numeroPaginas) {
		this.numeroPaginas = numeroPaginas;
	}

	public String getTipoPantalla() {
		return tipoPantalla;
	}

	@JsonSetter("P0TINV")
	public void setTipoPantalla(String tipoPantalla) {
		this.tipoPantalla = tipoPantalla;
	}

	/**
	 * @return the canal
	 */
	public String getCanal() {
		return canal;
	}

	/**
	 * @param canal the canal to set
	 */
	@JsonSetter("P0CANA")
	public void setCanal(String canal) {
		this.canal = canal;
	}
	
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservest/model/Afcrm119Salida.java`

**Size**: 2,169 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Afcrm119Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -657883350570621928L;
	private List<ComerciosSalida> listaComercios;
	private String cantidadPaginas;
	private String codigoError;
	private String mensajeError;
	private String fecha;
	private String hora;
	
	/**
	 * @return the listaComercios
	 */
	public List<ComerciosSalida> getListaComercios() {
		return listaComercios;
	}

	/**
	 * @param listaComercios the listaComercios to set
	 */
	@JsonSetter("P0LIST")
	public void setListaComercios(List<ComerciosSalida> listaComercios) {
		this.listaComercios = listaComercios;
	}

	/**
	 * @return the cantidadPaginas
	 */
	public String getCantidadPaginas() {
		return cantidadPaginas;
	}

	/**
	 * @param cantidadPaginas the cantidadPaginas to set
	 */
	@JsonSetter("P0CPAG")
	public void setCantidadPaginas(String cantidadPaginas) {
		this.cantidadPaginas = cantidadPaginas;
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
	@JsonSetter("P0COER")
	public void setCodigoError(String codigoError) {
		this.codigoError = codigoError;
	}

	/**
	 * @return the mensajeError
	 */
	public String getMensajeError() {
		return mensajeError;
	}

	/**
	 * @param mensajeError the mensajeError to set
	 */
	@JsonSetter("P0DEER")
	public void setMensajeError(String mensajeError) {
		this.mensajeError = mensajeError;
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
	@JsonSetter("P0FECH")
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
	@JsonSetter("P0HORA")
	public void setHora(String hora) {
		this.hora = hora;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservest/model/ComercioDatos.java`

**Size**: 3,339 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ComercioDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1553740890666540630L;
	private String rucComercio;
	private String codigoComercio;
	private String codigoComercioBanred;
	private String nombreComercio;
	private String descripcionComercio;
	private String codigoCategoria;
	private String descripcionCategoria;
	private String urlImagen;
	private String tipoPago;
	
	
	/**
	 * @return the rucComercio
	 */
	public String getRucComercio() {
		return rucComercio;
	}
	/**
	 * @param rucComercio the rucComercio to set
	 */
	@JsonSetter("P0RUCE")
	public void setRucComercio(String rucComercio) {
		this.rucComercio = rucComercio;
	}
	/**
	 * @return the codigoComercioBanred
	 */
	public String getCodigoComercioBanred() {
		return codigoComercioBanred;
	}
	
	/**
	 * @param codigoComercio the codigoComercio to set
	 */
	@JsonSetter("P0ESTB")
	public void setCodigoComercioBanred(String codigoComercioBanred) {
		this.codigoComercioBanred = codigoComercioBanred;
	}
	
	/**
	 * @return the codigoComercio
	 */
	public String getCodigoComercio() {
		return codigoComercio;
	}
	
	/**
	 * @param codigoComercio the codigoComercio to set
	 */
	@JsonSetter("P0ESTD")
	public void setCodigoComercio(String codigoComercio) {
		this.codigoComercio = codigoComercio;
	}
	
	/**
	 * @return the nombreComercio
	 */
	public String getNombreComercio() {
		return nombreComercio;
	}
	/**
	 * @param nombreComercio the nombreComercio to set
	 */
	@JsonSetter("P0NCOM")
	public void setNombreComercio(String nombreComercio) {
		this.nombreComercio = nombreComercio;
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
	@JsonSetter("P0URIM")
	public void setUrlImagen(String urlImagen) {
		this.urlImagen = urlImagen;
	}
	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}
	/**
	 * @param tipoPago the tipoPago to set
	 */
	@JsonSetter("P0TIPA")
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}
	/**
	 * @return the descripcionComercio
	 */
	public String getDescripcionComercio() {
		return descripcionComercio;
	}
	/**
	 * @param descripcionComercio the descripcionComercio to set
	 */
	@JsonSetter("P0DCOM")
	public void setDescripcionComercio(String descripcionComercio) {
		this.descripcionComercio = descripcionComercio;
	}
	
	/**
	 * @return the descripcionComercio
	 */
	public String getCodigoCategoria() {
		return codigoCategoria;
	}
	/**
	 * @param descripcionComercio the descripcionComercio to set
	 */
	@JsonSetter("P0CCAT")
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}
	
	/**
	 * @return the descripcionCategoria
	 */
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}
	/**
	 * @param descripcionCategoria the descripcionCategoria to set
	 */
	@JsonSetter("P0DCAT")
	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservest/model/ComerciosSalida.java`

**Size**: 722 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ComerciosSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -4366893971069512399L;
	private ComercioDatos comercioDatos;
	
	/**
	 * @return the comercioDatos
	 */
	public ComercioDatos getComercioDatos() {
		return comercioDatos;
	}
	/**
	 * @param comercioDatos the comercioDatos to set
	 */
	@JsonSetter("P0LIST")
	public void setComercioDatos(ComercioDatos comercioDatos) {
		this.comercioDatos = comercioDatos;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservest/model/DinBodyAfcrm119Entrada.java`

**Size**: 759 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyAfcrm119Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 3970487756608802439L;
	private Afcrm119Entrada afcrm119Entrada;

	/**
	 * @return the afcrm119Entrada
	 */
	public Afcrm119Entrada getAfcrm119Entrada() {
		return afcrm119Entrada;
	}

	/**
	 * @param afcrm119Entrada the afcrm119Entrada to set
	 */
	@JsonSetter("PRESTABBNIN")
	public void setAfcrm119Entrada(Afcrm119Entrada afcrm119Entrada) {
		this.afcrm119Entrada = afcrm119Entrada;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservest/model/DinBodyAfcrm119Salida.java`

**Size**: 746 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyAfcrm119Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 5581698651759084802L;
	private Afcrm119Salida afcrm119Salida;

	/**
	 * @return the afcrm119Salida
	 */
	public Afcrm119Salida getAfcrm119Salida() {
		return afcrm119Salida;
	}

	/**
	 * @param afcrm119Salida the afcrm119Salida to set
	 */
	@JsonSetter("PRESTABBNOUT")
	public void setAfcrm119Salida(Afcrm119Salida afcrm119Salida) {
		this.afcrm119Salida = afcrm119Salida;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/Bafcrm119Entrada.java`

**Size**: 2,584 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Bafcrm119Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 8199647496228812737L;
	private String tipoIdentificacion;
	private String numeroIdentificacion;
	private String codCategoriaServicio;
	private String valorFiltro;
	private String tipoPago;
	private String tipoBusqueda;
	private String tipoPantalla;

	/**
	 * @return the tipoIdentificacion
	 */
	public String getTipoIdentificacion() {
		return tipoIdentificacion;
	}

	/**
	 * @param tipoIdentificacion the tipoIdentificacion to set
	 */
	@JsonSetter("P1TIID")
	public void setTipoIdentificacion(String tipoIdentificacion) {
		this.tipoIdentificacion = tipoIdentificacion;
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
	@JsonSetter("P1NUID")
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}

	/**
	 * @return the codCategoriaServicio
	 */
	public String getCodCategoriaServicio() {
		return codCategoriaServicio;
	}

	/**
	 * @param codCategoriaServicio the codCategoriaServicio to set
	 */
	@JsonSetter("P1COCT")
	public void setCodCategoriaServicio(String codCategoriaServicio) {
		this.codCategoriaServicio = codCategoriaServicio;
	}

	/**
	 * @return the tipoBusqueda
	 */
	public String getTipoBusqueda() {
		return tipoBusqueda;
	}

	/**
	 * @param tipoBusqueda the tipoBusqueda to set
	 */
	@JsonSetter("P1TPBU")
	public void setTipoBusqueda(String tipoBusqueda) {
		this.tipoBusqueda = tipoBusqueda;
	}
	
	/**
	 * @return the valorFiltro
	 */
	public String getValorFiltro() {
		return valorFiltro;
	}
	
	/**
	 * @param valorFiltro the portal to set
	 */
	@JsonSetter("P1FILT")
	public void setValorFiltro(String valorFiltro) {
		this.valorFiltro = valorFiltro;
	}
	
	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the portal to set
	 */
	@JsonSetter("P1TIPG")
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}

	public String getTipoPantalla() {
		return tipoPantalla;
	}

	@JsonSetter("P1TINV")
	public void setTipoPantalla(String tipoPantalla) {
		this.tipoPantalla = tipoPantalla;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/Bafcrm119Salida.java`

**Size**: 1,830 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Bafcrm119Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 5682274018110055229L;
	private List<EmpresasSalida> listaEmpresas;
	private String codigoError;
	private String mensajeError;
	private String fecha;
	private String hora;
	
	/**
	 * @return the listaCategorias
	 */
	public List<EmpresasSalida> getListaEmpresas() {
		return listaEmpresas;
	}

	/**
	 * @param listaCategorias the listaCategorias to set
	 */
	@JsonSetter("P1LIST")
	public void setListaEmpresas(List<EmpresasSalida> listaEmpresas) {
		this.listaEmpresas = listaEmpresas;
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
	@JsonSetter("P1COER")
	public void setCodigoError(String codigoError) {
		this.codigoError = codigoError;
	}

	/**
	 * @return the mensajeError
	 */
	public String getMensajeError() {
		return mensajeError;
	}

	/**
	 * @param mensajeError the mensajeError to set
	 */
	@JsonSetter("P1DEER")
	public void setMensajeError(String mensajeError) {
		this.mensajeError = mensajeError;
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
	@JsonSetter("P1FECH")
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
	@JsonSetter("P1HORA")
	public void setHora(String hora) {
		this.hora = hora;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/DinBodyBafcrm119Entrada.java`

**Size**: 775 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyBafcrm119Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 4618255407008617681L;
	private Bafcrm119Entrada bafcrm119Entrada;

	/**
	 * @return the bafcrm119Entrada
	 */
	public Bafcrm119Entrada getBafcrm119Entrada() {
		return bafcrm119Entrada;
	}

	/**
	 * @param bafcrm119Entrada the bafcrm119Entrada to set
	 */
	@JsonSetter("PRESTSERBNIN")
	public void setBafcrm119Entrada(Bafcrm119Entrada bafcrm119Entrada) {
		this.bafcrm119Entrada = bafcrm119Entrada;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/DinBodyBafcrm119Salida.java`

**Size**: 762 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyBafcrm119Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 4303994409886721352L;
	private Bafcrm119Salida bafcrm119Salida;

	/**
	 * @return the bafcrm119Salida
	 */
	public Bafcrm119Salida getBafcrm119Salida() {
		return bafcrm119Salida;
	}

	/**
	 * @param bafcrm119Salida the bafcrm119Salida to set
	 */
	@JsonSetter("PRESTSERBNOUT")
	public void setBafcrm119Salida(Bafcrm119Salida bafcrm119Salida) {
		this.bafcrm119Salida = bafcrm119Salida;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/EmpresaDatos.java`

**Size**: 744 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class EmpresaDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1411826953536879595L;

	private EmpresaSubDatos empresaSubDatos;
	
	/**
	 * @return the categoriaDatos
	 */
	public EmpresaSubDatos getEmpresaSubDatos() {
		return empresaSubDatos;
	}
	/**
	 * @param categoriaDatos the categoriaDatos to set
	 */
	@JsonSetter("P1LIST")
	public void setEmpresaSubDatos(EmpresaSubDatos empresaSubDatos) {
		this.empresaSubDatos = empresaSubDatos;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/EmpresaSubDatos.java`

**Size**: 2,471 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class EmpresaSubDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1411826953536879595L;

	private List<ServiciosSalida> serviciosSalida;
	private String codigoCategoria;
	private String descripcionCategoria;
	private String codigoComercio;
	private String rucComercio;
	private String codigoComercioBanred;
	private String nombreComercio;
	private String indicadorPintarEmpresas;
	
	

	public String getCodigoCategoria() {
		return codigoCategoria;
	}
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}
	public String getCodigoComercio() {
		return codigoComercio;
	}
	public String getRucComercio() {
		return rucComercio;
	}
	public String getCodigoComercioBanred() {
		return codigoComercioBanred;
	}
	public String getNombreComercio() {
		return nombreComercio;
	}
	public String getIndicadorPintarEmpresas() {
		return indicadorPintarEmpresas;
	}
	
	@JsonSetter("P1CDCE")
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}
	
	@JsonSetter("P1DCTG")
	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}
	
	@JsonSetter("P1COCD")
	public void setCodigoComercio(String codigoComercio) {
		this.codigoComercio = codigoComercio;
	}
	
	@JsonSetter("P1RUCE")
	public void setRucComercio(String rucComercio) {
		this.rucComercio = rucComercio;
	}
	
	@JsonSetter("P1COCB")
	public void setCodigoComercioBanred(String codigoComercioBanred) {
		this.codigoComercioBanred = codigoComercioBanred;
	}
	
	@JsonSetter("P1NCOM")
	public void setNombreComercio(String nombreComercio) {
		this.nombreComercio = nombreComercio;
	}
	
	@JsonSetter("P1INPE")
	public void setIndicadorPintarEmpresas(String indicadorPintarEmpresas) {
		this.indicadorPintarEmpresas = indicadorPintarEmpresas;
	}
	/**
	 * @return the categoriaDatos
	 */
	public List<ServiciosSalida> getServiciosSalida() {
		return serviciosSalida;
	}
	/**
	 * @param categoriaDatos the categoriaDatos to set
	 */
	@JsonSetter("P1LSTS")
	public void setServiciosSalida(List<ServiciosSalida> serviciosSalida) {
		this.serviciosSalida = serviciosSalida;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/EmpresasSalida.java`

**Size**: 744 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class EmpresasSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 2103279467153167288L;
	private EmpresaSubDatos empresaSubDatos;
	
	/**
	 * @return the categoriaDatos
	 */
	public EmpresaSubDatos getEmpresaSubDatos() {
		return empresaSubDatos;
	}
	/**
	 * @param categoriaDatos the categoriaDatos to set
	 */
	@JsonSetter("P1LIST")
	public void setEmpresaSubDatos(EmpresaSubDatos empresaSubDatos) {
		this.empresaSubDatos = empresaSubDatos;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/ServicioDatos.java`

**Size**: 1,422 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ServicioDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 2103279467153167288L;
	private String codigoServicio;
	private String codigoServicioBanred;
	private String descripcionServicio;
	private String indicadorPintarServicios;

	
	
	public String getCodigoServicio() {
		return codigoServicio;
	}
	public String getCodigoServicioBanred() {
		return codigoServicioBanred;
	}
	public String getDescripcionServicio() {
		return descripcionServicio;
	}
	public String getIndicadorPintarServicios() {
		return indicadorPintarServicios;
	}
	
	@JsonSetter("P1COSD")
	public void setCodigoServicio(String codigoServicio) {
		this.codigoServicio = codigoServicio;
	}
	
	@JsonSetter("P1COSB")
	public void setCodigoServicioBanred(String codigoServicioBanred) {
		this.codigoServicioBanred = codigoServicioBanred;
	}
	
	@JsonSetter("P1NSER")
	public void setDescripcionServicio(String descripcionServicio) {
		this.descripcionServicio = descripcionServicio;
	}

	@JsonSetter("P1INPS")
	public void setIndicadorPintarServicios(String indicadorPintarServicios) {
		this.indicadorPintarServicios = indicadorPintarServicios;
	}
	

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservfilt/model/ServiciosSalida.java`

**Size**: 725 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ServiciosSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 2103279467153167288L;
	private ServicioDatos servicioDatos;
	
	/**
	 * @return the categoriaDatos
	 */
	public ServicioDatos getServicioDatos() {
		return servicioDatos;
	}
	/**
	 * @param categoriaDatos the categoriaDatos to set
	 */
	@JsonSetter("P1LSTS")
	public void setServicioDatos(ServicioDatos servicioDatos) {
		this.servicioDatos = servicioDatos;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservsubcat/model/Afcrm101Entrada.java`

**Size**: 4,167 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Afcrm101Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -6072797542257263683L;
	private String tipoIdentificacion;
	private String numeroIdentificacion;
	private String codigoCategoria;
	private String descripcionCategoria;
	private String codigoComercio;
	private String codigoComercioBanred;
	private String nombreComercio;
	private String rucComercio;
	private String tipoPago;
	private String canal;
	private String portal;
	private String tipoPantalla;

	/**
	 * @return the tipoIdentificacion
	 */
	public String getTipoIdentificacion() {
		return tipoIdentificacion;
	}

	/**
	 * @param tipoIdentificacion the tipoIdentificacion to set
	 */
	@JsonSetter("P0TIPID")
	public void setTipoIdentificacion(String tipoIdentificacion) {
		this.tipoIdentificacion = tipoIdentificacion;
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
	@JsonSetter("P0IDENT")
	public void setNumeroIdentificacion(String numeroIdentificacion) {
		this.numeroIdentificacion = numeroIdentificacion;
	}

	/**
	 * @return the codigoCategoria
	 */
	public String getCodigoCategoria() {
		return codigoCategoria;
	}

	/**
	 * @param codigoCategoria the codigoCategoria to set
	 */
	@JsonSetter("P0COCAT")
	public void setCodigoCategoria(String codigoCategoria) {
		this.codigoCategoria = codigoCategoria;
	}

	/**
	 * @return the descripcionCategoria
	 */
	public String getDescripcionCategoria() {
		return descripcionCategoria;
	}

	/**
	 * @param descripcionCategoria the descripcionCategoria to set
	 */
	@JsonSetter("P0DESCA")
	public void setDescripcionCategoria(String descripcionCategoria) {
		this.descripcionCategoria = descripcionCategoria;
	}
	
	/**
	 * @return the codigoComercio
	 */
	public String getCodigoComercio() {
		return codigoComercio;
	}

	/**
	 * @param codigoComercio the codigoComercio to set
	 */
	@JsonSetter("P0CDCOD")
	public void setCodigoComercio(String codigoComercio) {
		this.codigoComercio = codigoComercio;
	}
	
	/**
	 * @return the codigoComercioBanred
	 */
	public String getCodigoComercioBanred() {
		return codigoComercioBanred;
	}

	/**
	 * @param codigoComercioBanred the codigoComercioBanred to set
	 */
	@JsonSetter("P0CDCOB")
	public void setCodigoComercioBanred(String codigoComercioBanred) {
		this.codigoComercioBanred = codigoComercioBanred;
	}
	
	/**
	 * @return the nombreComercio
	 */
	public String getNombreComercio() {
		return nombreComercio;
	}

	/**
	 * @param nombreComercio the nombreComercio to set
	 */
	@JsonSetter("P0NOMCO")
	public void setNombreComercio(String nombreComercio) {
		this.nombreComercio = nombreComercio;
	}
	
	/**
	 * @return the rucComercio
	 */
	public String getRucComercio() {
		return rucComercio;
	}

	/**
	 * @param rucComercio the rucComercio to set
	 */
	@JsonSetter("P0RUCOM")
	public void setRucComercio(String rucComercio) {
		this.rucComercio = rucComercio;
	}

	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}

	/**
	 * @param tipoPago the tipoPago to set
	 */
	@JsonSetter("P0TIPA")
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}
	
	/**
	 * @return the numeroPaginas
	 */
	public String getCanal() {
		return canal;
	}

	/**
	 * @param numeroPaginas the numeroPaginas to set
	 */
	@JsonSetter("P0CANA")
	public void setCanal(String canal) {
		this.canal = canal;
	}
	
	/**
	 * @return the portal
	 */
	public String getPortal() {
		return portal;
	}

	/**
	 * @param portal the portal to set
	 */
	@JsonSetter("P0PORT")
	public void setPortal(String portal) {
		this.portal = portal;
	}

	public String getTipoPantalla() {
		return tipoPantalla;
	}

	@JsonSetter("P0TINV")
	public void setTipoPantalla(String tipoPantalla) {
		this.tipoPantalla = tipoPantalla;
	}
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservsubcat/model/Afcrm101Salida.java`

**Size**: 1,838 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class Afcrm101Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -657883350570621928L;
	private List<ServiciosSalida> listaServicios;
	private String codigoError;
	private String mensajeError;
	private String fecha;
	private String hora;
	
	/**
	 * @return the listaServicios
	 */
	public List<ServiciosSalida> getListaServicios() {
		return listaServicios;
	}

	/**
	 * @param listaServicios the listaServicios to set
	 */
	@JsonSetter("P0LIST")
	public void setListaServicios(List<ServiciosSalida> listaServicios) {
		this.listaServicios = listaServicios;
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
	@JsonSetter("P0COER")
	public void setCodigoError(String codigoError) {
		this.codigoError = codigoError;
	}

	/**
	 * @return the mensajeError
	 */
	public String getMensajeError() {
		return mensajeError;
	}

	/**
	 * @param mensajeError the mensajeError to set
	 */
	@JsonSetter("P0DEER")
	public void setMensajeError(String mensajeError) {
		this.mensajeError = mensajeError;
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
	@JsonSetter("P0FECH")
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
	@JsonSetter("P0HORA")
	public void setHora(String hora) {
		this.hora = hora;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservsubcat/model/DinBodyAfcrm101Entrada.java`

**Size**: 761 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyAfcrm101Entrada implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 3970487756608802439L;
	private Afcrm101Entrada afcrm101Entrada;

	/**
	 * @return the afcrm101Entrada
	 */
	public Afcrm101Entrada getAfcrm101Entrada() {
		return afcrm101Entrada;
	}

	/**
	 * @param afcrm101Entrada the afcrm101Entrada to set
	 */
	@JsonSetter("VALDATAINP")
	public void setAfcrm101Entrada(Afcrm101Entrada afcrm101Entrada) {
		this.afcrm101Entrada = afcrm101Entrada;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservsubcat/model/DinBodyAfcrm101Salida.java`

**Size**: 747 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class DinBodyAfcrm101Salida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = 5581698651759084802L;
	private Afcrm101Salida afcrm101Salida;

	/**
	 * @return the afcrm101Salida
	 */
	public Afcrm101Salida getAfcrm101Salida() {
		return afcrm101Salida;
	}

	/**
	 * @param afcrm101Salida the afcrm101Salida to set
	 */
	@JsonSetter("VALDATAOUT")
	public void setAfcrm101Salida(Afcrm101Salida afcrm101Salida) {
		this.afcrm101Salida = afcrm101Salida;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservsubcat/model/MarcaDatos.java`

**Size**: 1,313 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class MarcaDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1553740890666540630L;
	private String codigoEntidad;
	private String codigoMarca;
	private String esCuentaDiners;
	
	/**
	 * @return the codigoEntidad
	 */
	public String getCodigoEntidad() {
		return codigoEntidad;
	}
	/**
	 * @param codigoEntidad the codigoEntidad to set
	 */
	@JsonSetter("P0ENTI")
	public void setCodigoEntidad(String codigoEntidad) {
		this.codigoEntidad = codigoEntidad;
	}
	/**
	 * @return the codigoMarca
	 */
	public String getCodigoMarca() {
		return codigoMarca;
	}
	/**
	 * @param codigoMarca the codigoMarca to set
	 */
	@JsonSetter("P0MARC")
	public void setCodigoMarca(String codigoMarca) {
		this.codigoMarca = codigoMarca;
	}
	/**
	 * @return the esCuentaDiners
	 */
	public String getEsCuentaDiners() {
		return esCuentaDiners;
	}
	/**
	 * @param esCuentaDiners the esCuentaDiners to set
	 */
	@JsonSetter("P0ESCD")
	public void setEsCuentaDiners(String esCuentaDiners) {
		this.esCuentaDiners = esCuentaDiners;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservsubcat/model/MarcasSalida.java`

**Size**: 683 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class MarcasSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -4366893971069512399L;
	private MarcaDatos marcaDatos;
	
	/**
	 * @return the marcaDatos
	 */
	public MarcaDatos getMarcaDatos() {
		return marcaDatos;
	}
	/**
	 * @param marcaDatos the marcaDatos to set
	 */
	@JsonSetter("P0LSTM")
	public void setMarcaDatos(MarcaDatos marcaDatos) {
		this.marcaDatos = marcaDatos;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservsubcat/model/ServicioDatos.java`

**Size**: 3,339 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model;

import java.io.Serializable;
import java.util.List;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ServicioDatos implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -1553740890666540630L;
	private String codigoServicio;
	private String codigoServicioBanred;
	private String descripcionServicio;
	private String idFormulario;
	private String urlImagen;
	private String tipoPago;
	private String fechaDiaHabil;
	private String horaMaximaCargarArchivo;
	private List<MarcasSalida> listaMarcas;
	
	/**
	 * @return the codigoServicio
	 */
	public String getCodigoServicio() {
		return codigoServicio;
	}
	/**
	 * @param codigoServicio the codigoServicio to set
	 */
	@JsonSetter("P0COSD")
	public void setCodigoServicio(String codigoServicio) {
		this.codigoServicio = codigoServicio;
	}
	/**
	 * @return the codigoServicioBanred
	 */
	public String getCodigoServicioBanred() {
		return codigoServicioBanred;
	}
	/**
	 * @param codigoServicioBanred the codigoServicioBanred to set
	 */
	@JsonSetter("P0COSB")
	public void setCodigoServicioBanred(String codigoServicioBanred) {
		this.codigoServicioBanred = codigoServicioBanred;
	}
	/**
	 * @return the descripcionServicio
	 */
	public String getDescripcionServicio() {
		return descripcionServicio;
	}
	/**
	 * @param descripcionServicio the descripcionServicio to set
	 */
	@JsonSetter("P0DESV")
	public void setDescripcionServicio(String descripcionServicio) {
		this.descripcionServicio = descripcionServicio;
	}
	/**
	 * @return the idFormulario
	 */
	public String getIdFormulario() {
		return idFormulario;
	}
	/**
	 * @param idFormulario the idFormulario to set
	 */
	@JsonSetter("P0IDFR")
	public void setIdFormulario(String idFormulario) {
		this.idFormulario = idFormulario;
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
	@JsonSetter("P0URIM")
	public void setUrlImagen(String urlImagen) {
		this.urlImagen = urlImagen;
	}
	/**
	 * @return the tipoPago
	 */
	public String getTipoPago() {
		return tipoPago;
	}
	/**
	 * @param tipoPago the tipoPago to set
	 */
	@JsonSetter("P0TIPA")
	public void setTipoPago(String tipoPago) {
		this.tipoPago = tipoPago;
	}
	/**
	 * @return the fechaDiaHabil
	 */
	public String getFechaDiaHabil() {
		return fechaDiaHabil;
	}
	/**
	 * @param fechaDiaHabil the fechaDiaHabil to set
	 */
	@JsonSetter("P0FEDH")
	public void setFechaDiaHabil(String fechaDiaHabil) {
		this.fechaDiaHabil = fechaDiaHabil;
	}
	/**
	 * @return the fechaDiaHabil
	 */
	public String getHoraMaximaCargarArchivo() {
		return horaMaximaCargarArchivo;
	}
	/**
	 * @param tipoPago the tipoPago to set
	 */
	@JsonSetter("P0HMCA")
	public void seHoraMaximaCargarArchivo(String horaMaximaCargarArchivo) {
		this.horaMaximaCargarArchivo = horaMaximaCargarArchivo;
	}
	/**
	 * @return the listaMarcas
	 */
	public List<MarcasSalida> getListaMarcas() {
		return listaMarcas;
	}
	
	/**
	 * @param listaMarcas the listaMarcas to set
	 */
	@JsonSetter("P0LSTM")
	public void setListaMarcas(List<MarcasSalida> listaMarcas) {
		this.listaMarcas = listaMarcas;
	}
	
}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/consultaservsubcat/model/ServiciosSalida.java`

**Size**: 725 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model;

import java.io.Serializable;

import com.fasterxml.jackson.annotation.JsonSetter;

import io.quarkus.runtime.annotations.RegisterForReflection;

@RegisterForReflection
public class ServiciosSalida implements Serializable {

	/**
	 * 
	 */
	private static final long serialVersionUID = -4366893971069512399L;
	private ServicioDatos servicioDatos;
	
	/**
	 * @return the servicioDatos
	 */
	public ServicioDatos getServicioDatos() {
		return servicioDatos;
	}
	/**
	 * @param servicioDatos the servicioDatos to set
	 */
	@JsonSetter("P0LIST")
	public void setServicioDatos(ServicioDatos servicioDatos) {
		this.servicioDatos = servicioDatos;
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
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/extensiones/Afcrm101Properties.java`

**Size**: 1,585 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.extensiones;

import javax.enterprise.context.RequestScoped;
import javax.inject.Inject;

import org.eclipse.microprofile.config.inject.ConfigProperty;

@RequestScoped
public class Afcrm101Properties {

	@Inject
	@ConfigProperty(name = "as400.afcrm101.comandoRPG")
	String comandoRPG;

	@Inject
	@ConfigProperty(name = "as400.afcrm101.hostname")
	String hostname;
	@Inject
	@ConfigProperty(name = "as400.afcrm101.libraryList")
	String libraryList;
	@Inject
	@ConfigProperty(name = "as400.afcrm101.limpiarCache")
	String limpiarCache;
	@Inject
	@ConfigProperty(name = "as400.afcrm101.moduloRPG")
	String moduloRPG;
	@Inject
	@ConfigProperty(name = "as400.afcrm101.rutaPath")
	String rutaPath;

	@Inject
	@ConfigProperty(name = "as400.afcrm101.ServiciosSubCategoria.programa")
	String programaServiciosSubCategoria;

	/**
	 * @return the comandoRPG
	 */
	public String getComandoRPG() {
		return comandoRPG;
	}

	/**
	 * @return the hostname
	 */
	public String getHostname() {
		return hostname;
	}

	/**
	 * @return the libraryList
	 */
	public String getLibraryList() {
		return libraryList;
	}

	/**
	 * @return the limpiarCache
	 */
	public String getLimpiarCache() {
		return limpiarCache;
	}

	/**
	 * @return the moduloRPG
	 */
	public String getModuloRPG() {
		return moduloRPG;
	}

	/**
	 * @return the rutaPath
	 */
	public String getRutaPath() {
		return rutaPath;
	}

	/**
	 * @return the programaServiciosSubCategoria
	 */
	public String getProgramaServiciosSubCategoria() {
		return programaServiciosSubCategoria;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/extensiones/Afcrm117Properties.java`

**Size**: 1,570 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.extensiones;

import javax.enterprise.context.RequestScoped;
import javax.inject.Inject;

import org.eclipse.microprofile.config.inject.ConfigProperty;

@RequestScoped
public class Afcrm117Properties {

	@Inject
	@ConfigProperty(name = "as400.afcrm117.comandoRPG")
	String comandoRPG;

	@Inject
	@ConfigProperty(name = "as400.afcrm117.hostname")
	String hostname;
	@Inject
	@ConfigProperty(name = "as400.afcrm117.libraryList")
	String libraryList;
	@Inject
	@ConfigProperty(name = "as400.afcrm117.limpiarCache")
	String limpiarCache;
	@Inject
	@ConfigProperty(name = "as400.afcrm117.moduloRPG")
	String moduloRPG;
	@Inject
	@ConfigProperty(name = "as400.afcrm117.rutaPath")
	String rutaPath;

	@Inject
	@ConfigProperty(name = "as400.afcrm117.ServiciosCategoria.programa")
	String programaServiciosCategoria;

	/**
	 * @return the comandoRPG
	 */
	public String getComandoRPG() {
		return comandoRPG;
	}

	/**
	 * @return the hostname
	 */
	public String getHostname() {
		return hostname;
	}

	/**
	 * @return the libraryList
	 */
	public String getLibraryList() {
		return libraryList;
	}

	/**
	 * @return the limpiarCache
	 */
	public String getLimpiarCache() {
		return limpiarCache;
	}

	/**
	 * @return the moduloRPG
	 */
	public String getModuloRPG() {
		return moduloRPG;
	}

	/**
	 * @return the rutaPath
	 */
	public String getRutaPath() {
		return rutaPath;
	}

	/**
	 * @return the programaServiciosCategoria
	 */
	public String getProgramaServiciosCategoria() {
		return programaServiciosCategoria;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/extensiones/Afcrm119Properties.java`

**Size**: 1,600 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.extensiones;

import javax.enterprise.context.RequestScoped;
import javax.inject.Inject;

import org.eclipse.microprofile.config.inject.ConfigProperty;

@RequestScoped
public class Afcrm119Properties {

	@Inject
	@ConfigProperty(name = "as400.afcrm119.comandoRPG")
	String comandoRPG;

	@Inject
	@ConfigProperty(name = "as400.afcrm119.hostname")
	String hostname;
	@Inject
	@ConfigProperty(name = "as400.afcrm119.libraryList")
	String libraryList;
	@Inject
	@ConfigProperty(name = "as400.afcrm119.limpiarCache")
	String limpiarCache;
	@Inject
	@ConfigProperty(name = "as400.afcrm119.moduloRPG")
	String moduloRPG;
	@Inject
	@ConfigProperty(name = "as400.afcrm119.rutaPath")
	String rutaPath;

	@Inject
	@ConfigProperty(name = "as400.afcrm119.ServiciosEstablecimiento.programa")
	String programaServiciosEstablecimiento;

	/**
	 * @return the comandoRPG
	 */
	public String getComandoRPG() {
		return comandoRPG;
	}

	/**
	 * @return the hostname
	 */
	public String getHostname() {
		return hostname;
	}

	/**
	 * @return the libraryList
	 */
	public String getLibraryList() {
		return libraryList;
	}

	/**
	 * @return the limpiarCache
	 */
	public String getLimpiarCache() {
		return limpiarCache;
	}

	/**
	 * @return the moduloRPG
	 */
	public String getModuloRPG() {
		return moduloRPG;
	}

	/**
	 * @return the rutaPath
	 */
	public String getRutaPath() {
		return rutaPath;
	}

	/**
	 * @return the programaServiciosEstablecimiento
	 */
	public String getProgramaServiciosEstablecimiento() {
		return programaServiciosEstablecimiento;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/extensiones/GeneralProperties.java`

**Size**: 423 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.extensiones;

import org.eclipse.microprofile.config.inject.ConfigProperty;

import javax.enterprise.context.RequestScoped;
import javax.inject.Inject;

@RequestScoped
public class GeneralProperties {
	@Inject
	@ConfigProperty(name = "as400.afcrm101.usuarios")
	String usuarios;

	/**
	 * @return the usuarios
	 */
	public String getUsuarios() {
		return usuarios;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/extensiones/ObjectExt.java`

**Size**: 933 characters

```java
/**
 * 
 */
package ec.com.dinersclub.dddmodules.infrastructure.extensiones;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;

import ec.com.dinersclub.excepciones.MicroservicioExcepcion;

/**
 * Método de extension para strings
 *
 */
public final class ObjectExt {

	private ObjectExt() {

	}

	public static String convertirObjetToString(Object conectorAS400Entrada) {
		ObjectMapper objectMapper = new ObjectMapper();
		String jsonIn = "";
		try {
			return objectMapper.writeValueAsString(conectorAS400Entrada);
		} catch (JsonProcessingException e) {
			return jsonIn;
		}
	}
	
	public static String toJson(Object object) {
		ObjectMapper objectMapper = new ObjectMapper();

		try {
			return objectMapper.writeValueAsString(object);
		} catch (JsonProcessingException ex) {
			throw new MicroservicioExcepcion(ex, "ObjectExt trasformar Object a Json");
		}
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/extensiones/StringExt.java`

**Size**: 758 characters

```java
/**
 * 
 */
package ec.com.dinersclub.dddmodules.infrastructure.extensiones;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;

/**
 * Método de extension para strings
 *
 */
public final class StringExt {

	private StringExt() {

	}

	public static String convertirObjetToString(Object conectorAS400Entrada) {
		ObjectMapper objectMapper = new ObjectMapper();
		String jsonIn = "";
		try {
			return objectMapper.writeValueAsString(conectorAS400Entrada);
		} catch (JsonProcessingException e) {
			return jsonIn;
		}
	}

	public static String validarNulosString(String valor) {

		if (valor == null) {
			return "";
		}

		if (valor.isBlank()) {
			return "";
		}

		return valor.trim();

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/propiedades/Afcrm117Properties.java`

**Size**: 1,576 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.propiedades;

import org.eclipse.microprofile.config.inject.ConfigProperty;

import javax.enterprise.context.RequestScoped;
import javax.inject.Inject;

@RequestScoped
public class Afcrm117Properties {

	@Inject
	@ConfigProperty(name = "as400.afcrm117.comandoRPG")
	String comandoRPG;

	@Inject
	@ConfigProperty(name = "as400.afcrm117.hostname")
	String hostname;
	@Inject
	@ConfigProperty(name = "as400.afcrm117.libraryList")
	String libraryList;
	@Inject
	@ConfigProperty(name = "as400.afcrm117.limpiarCache")
	String limpiarCache;
	@Inject
	@ConfigProperty(name = "as400.afcrm117.moduloRPG")
	String moduloRPG;
	@Inject
	@ConfigProperty(name = "as400.afcrm117.rutaPath")
	String rutaPath;

	@Inject
	@ConfigProperty(name = "as400.afcrm117.ServiciosCategoriaFiltro.programa")
	String programaServiciosCategoria;

	/**
	 * @return the comandoRPG
	 */
	public String getComandoRPG() {
		return comandoRPG;
	}

	/**
	 * @return the hostname
	 */
	public String getHostname() {
		return hostname;
	}

	/**
	 * @return the libraryList
	 */
	public String getLibraryList() {
		return libraryList;
	}

	/**
	 * @return the limpiarCache
	 */
	public String getLimpiarCache() {
		return limpiarCache;
	}

	/**
	 * @return the moduloRPG
	 */
	public String getModuloRPG() {
		return moduloRPG;
	}

	/**
	 * @return the rutaPath
	 */
	public String getRutaPath() {
		return rutaPath;
	}

	/**
	 * @return the programaServiciosCategoria
	 */
	public String getProgramaServiciosCategoria() {
		return programaServiciosCategoria;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/propiedades/Bafcrm119Properties.java`

**Size**: 1,584 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.propiedades;

import org.eclipse.microprofile.config.inject.ConfigProperty;

import javax.enterprise.context.RequestScoped;
import javax.inject.Inject;

@RequestScoped
public class Bafcrm119Properties {

	@Inject
	@ConfigProperty(name = "as400.bafcrm119.comandoRPG")
	String comandoRPG;

	@Inject
	@ConfigProperty(name = "as400.bafcrm119.hostname")
	String hostname;
	@Inject
	@ConfigProperty(name = "as400.bafcrm119.libraryList")
	String libraryList;
	@Inject
	@ConfigProperty(name = "as400.bafcrm119.limpiarCache")
	String limpiarCache;
	@Inject
	@ConfigProperty(name = "as400.bafcrm119.moduloRPG")
	String moduloRPG;
	@Inject
	@ConfigProperty(name = "as400.bafcrm119.rutaPath")
	String rutaPath;

	@Inject
	@ConfigProperty(name = "as400.bafcrm119.ServiciosCategoriaFiltro.programa")
	String programaServiciosCategoria;

	/**
	 * @return the comandoRPG
	 */
	public String getComandoRPG() {
		return comandoRPG;
	}

	/**
	 * @return the hostname
	 */
	public String getHostname() {
		return hostname;
	}

	/**
	 * @return the libraryList
	 */
	public String getLibraryList() {
		return libraryList;
	}

	/**
	 * @return the limpiarCache
	 */
	public String getLimpiarCache() {
		return limpiarCache;
	}

	/**
	 * @return the moduloRPG
	 */
	public String getModuloRPG() {
		return moduloRPG;
	}

	/**
	 * @return the rutaPath
	 */
	public String getRutaPath() {
		return rutaPath;
	}

	/**
	 * @return the programaServiciosCategoria
	 */
	public String getProgramaServiciosCategoria() {
		return programaServiciosCategoria;
	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/providers/AS400ProviderMapper.java`

**Size**: 1,889 characters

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

public class AS400ProviderMapper implements ResponseExceptionMapper<RuntimeException> {

	private ObjectMapper mapper;

	public AS400ProviderMapper() {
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
			return new MicroservicioExcepcion(null, "Conector AS-400", reason, reason);
		}
	}

	private static String getBody(Response response) {
		ByteArrayInputStream is = (ByteArrayInputStream) response.getEntity();
		byte[] bytes = new byte[is.available()];
		is.read(bytes, 0, is.available());
		return new String(bytes);
	}

	private IDinError obtenerDinError(String msgJson) {

		try {

			return mapper.readValue(msgJson, new TypeReference<ResponseAS400<Object>>() {
			}).getDinError();

		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e);
		}

	}
}
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/proxy/ConectorAs400Service.java`

**Size**: 679 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.proxy;

import javax.annotation.security.PermitAll;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.annotation.RegisterProvider;
import org.eclipse.microprofile.rest.client.inject.RegisterRestClient;

import ec.com.dinersclub.dddmodules.infrastructure.providers.AS400ProviderMapper;

@Path("/v2")
@RegisterProvider(value = AS400ProviderMapper.class, priority = 50)
@RegisterRestClient(configKey = "conectorAs400-api")
public interface ConectorAs400Service {

	@POST
	@PermitAll
	@Path("/AS400/ejecutar")
	Response ejecutarAS400(String jsonIn);

}
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/proxy/ConectorAs400ServiceCalidad.java`

**Size**: 689 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.proxy;

import javax.annotation.security.PermitAll;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.annotation.RegisterProvider;
import org.eclipse.microprofile.rest.client.inject.RegisterRestClient;

import ec.com.dinersclub.dddmodules.infrastructure.providers.AS400ProviderMapper;

@Path("/v2")
@RegisterProvider(value = AS400ProviderMapper.class, priority = 50)
@RegisterRestClient(configKey = "conectorAs400-apiCal")
public interface ConectorAs400ServiceCalidad {

	@POST
	@PermitAll
	@Path("/AS400/ejecutar")
	Response ejecutarAS400(String jsonIn);

}
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/repository/ServiciosCategoriaFiltroRepository.java`

**Size**: 8,029 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.repository;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import javax.ws.rs.core.Response;

import org.eclipse.microprofile.rest.client.inject.RestClient;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.Empresas;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.Servicios;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model.EmpresaSubDatos;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model.Bafcrm119Entrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model.DinBodyBafcrm119Entrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservfilt.model.DinBodyBafcrm119Salida;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.GeneralProperties;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.StringExt;
import ec.com.dinersclub.dddmodules.infrastructure.propiedades.Bafcrm119Properties;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.ConectorAs400Service;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.ConectorAs400ServiceCalidad;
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
public class ServiciosCategoriaFiltroRepository {

	@Inject
	@RestClient
	ConectorAs400Service conectorAs400Service;

	@Inject
	@RestClient
	ConectorAs400ServiceCalidad conectorAs400ServiceCalidad;

	@Inject
	Bafcrm119Properties bafcrm119Properties;

	@Inject
	GeneralProperties generalProperties;

	ObjectMapper mapper;

	public ServiciosCategoriaFiltroRepository() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	public ResponseMs<DinBodyResponseServiciosCategoria> ejecutarAS400(RequestMs<DinBodyRequestServiciosCategoria> command)
			throws AbstractMsExcepcion {

		HeaderAS400 header = new FactoryAS400().mapearDinHeader(command.getDinHeader());
		header.setComandoRPG(bafcrm119Properties.getComandoRPG());
		header.setHostname(bafcrm119Properties.getHostname());
		header.setLibraryList(bafcrm119Properties.getLibraryList());
		header.setLimpiarCache(bafcrm119Properties.getLimpiarCache());
		header.setModuloRPG(bafcrm119Properties.getModuloRPG());
		header.setPrograma(bafcrm119Properties.getProgramaServiciosCategoria());
		header.setRutaPath(bafcrm119Properties.getRutaPath());

		DinBodyBafcrm119Entrada dinBody = new DinBodyBafcrm119Entrada();
		Bafcrm119Entrada bafcrm119Entrada = new Bafcrm119Entrada();
		bafcrm119Entrada.setTipoIdentificacion(command.getDinBody().getTipoIdentificacion());
		bafcrm119Entrada.setNumeroIdentificacion(command.getDinBody().getNumeroIdentificacion());
		bafcrm119Entrada.setCodCategoriaServicio(command.getDinBody().getCodCategoriaServicio() == null ? "0" : command.getDinBody().getCodCategoriaServicio());
		bafcrm119Entrada.setTipoPago(command.getDinBody().getTipoPago() == null ? "B" : command.getDinBody().getTipoPago());
		bafcrm119Entrada.setValorFiltro(command.getDinBody().getValorFiltro());
		bafcrm119Entrada.setTipoBusqueda(command.getDinBody().getTipoBusqueda());
		bafcrm119Entrada.setTipoPantalla(StringExt.validarNulosString(command.getDinBody().getTipoPantalla()));
		dinBody.setBafcrm119Entrada(bafcrm119Entrada);

		RequestAS400<DinBodyBafcrm119Entrada> request = new RequestAS400<>(header, dinBody);
		//ResponseMs<DinBodyResponseServiciosCategoria> respuesta = null;
		
		//TODO QUITAR
		String[] usuarios = generalProperties.getUsuarios().split(",");
		int getArrayIndex = Arrays.asList(usuarios).indexOf(command.getDinHeader().getUsuario());
		if(getArrayIndex < 0) {
			Response respuesta = conectorAs400ServiceCalidad.ejecutarAS400(StringExt.convertirObjetToString(request));
			var respuestaConector = this.procesarRespuestaAS400(respuesta.readEntity(ObjectNode.class));			
			return this.procesarRespuesta(respuestaConector, command);
			
			
		}

		Response respuesta = conectorAs400Service.ejecutarAS400(StringExt.convertirObjetToString(request));
		var respuestaConector = this.procesarRespuestaAS400(respuesta.readEntity(ObjectNode.class));	
		return this.procesarRespuesta(respuestaConector, command);

	}

	private ResponseAS400<DinBodyBafcrm119Salida> procesarRespuestaAS400(ObjectNode respuetasAS400)
			throws AbstractMsExcepcion {

		try {
			return mapper.readValue(respuetasAS400.toString(),
					new TypeReference<ResponseAS400<DinBodyBafcrm119Salida>>() {
					});

		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e);
		}

	}
	
	
	/**
	 * Procesa la respuesta del microservicio
	 */
	
	
	private ResponseMs<DinBodyResponseServiciosCategoria> procesarRespuesta(
			ResponseAS400<DinBodyBafcrm119Salida> responseAs400, RequestMs<DinBodyRequestServiciosCategoria> command) {

		if (!responseAs400.getDinError().getCodigo().equals("0000")) {
			throw new MicroservicioError(responseAs400.getDinError().getCodigo(), "respuesta AS400 GESTOR", responseAs400.getDinError().getMensaje(),
					responseAs400.getDinError().getDetalle());
		}

		var obj = new DinBodyResponseServiciosCategoria();
		obj.setListaEmpresas(this.obtenerEmpresas(responseAs400));

		return new ResponseMs<>(command.getDinHeader(), obj);
	}

	private List<Empresas> obtenerEmpresas(ResponseAS400<DinBodyBafcrm119Salida> conectorAS400Salida) {

		List<Empresas> empresas = new ArrayList<>();

		try{
			if(conectorAS400Salida.getDinBody().getBafcrm119Salida().getListaEmpresas() != null){
				empresas = conectorAS400Salida.getDinBody().getBafcrm119Salida().getListaEmpresas().stream()
						.filter(empresa -> !empresa.getEmpresaSubDatos().getCodigoCategoria().equals("0"))
						.map(empresa -> new Empresas(
										empresa.getEmpresaSubDatos().getCodigoCategoria(),
										empresa.getEmpresaSubDatos().getDescripcionCategoria(),
										empresa.getEmpresaSubDatos().getCodigoComercio(),
										empresa.getEmpresaSubDatos().getRucComercio(),
										empresa.getEmpresaSubDatos().getCodigoComercioBanred(),
										empresa.getEmpresaSubDatos().getNombreComercio(),
										empresa.getEmpresaSubDatos().getIndicadorPintarEmpresas().equals("1")?true:false,
										this.obtenerServicios(empresa.getEmpresaSubDatos())
								)
						).collect(Collectors.toList()); 
			}
		} catch (Exception e){
			return empresas;
		}

		return empresas;

	}

	private List<Servicios> obtenerServicios(EmpresaSubDatos empresa) {

		List<Servicios> servicios = new ArrayList<>();

		try{
			if(empresa.getServiciosSalida() != null){
				servicios = empresa.getServiciosSalida().stream()
						.map(servicio -> new Servicios(
										servicio.getServicioDatos().getCodigoServicio(),
										servicio.getServicioDatos().getCodigoServicioBanred(),
										servicio.getServicioDatos().getDescripcionServicio(),
										servicio.getServicioDatos().getIndicadorPintarServicios().equals("1")?true:false
								)
						).collect(Collectors.toList());
			}
		} catch (Exception e){
			return servicios;
		}

		return servicios;

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/repository/ServiciosCategoriaRepository.java`

**Size**: 4,915 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.repository;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import javax.ws.rs.core.Response;

import ec.com.dinersclub.dddmodules.infrastructure.extensiones.GeneralProperties;
import org.eclipse.microprofile.rest.client.inject.RestClient;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model.Afcrm117Entrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model.DinBodyAfcrm117Entrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model.DinBodyAfcrm117Salida;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.Afcrm117Properties;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.StringExt;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.ConectorAs400Service;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.ConectorAs400ServiceCalidad;
import ec.com.dinersclub.dto.FactoryAS400;
import ec.com.dinersclub.dto.HeaderAS400;
import ec.com.dinersclub.dto.RequestAS400;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

import java.util.Arrays;

@ApplicationScoped
public class ServiciosCategoriaRepository {

	@Inject
	@RestClient
	ConectorAs400Service conectorAs400Service;
	
	@Inject
	@RestClient
	ConectorAs400ServiceCalidad conectorAs400ServiceCalidad;

	@Inject
	Afcrm117Properties afcrm117Properties;

	@Inject
	GeneralProperties generalProperties;

	ObjectMapper mapper;

	public ServiciosCategoriaRepository() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	public ResponseAS400<DinBodyAfcrm117Salida> ejecutarAS400(RequestMs<DinBodyRequestServiciosCategoria> command)
			throws AbstractMsExcepcion {

		HeaderAS400 header = new FactoryAS400().mapearDinHeader(command.getDinHeader());
		header.setComandoRPG(afcrm117Properties.getComandoRPG());
		header.setHostname(afcrm117Properties.getHostname());
		header.setLibraryList(afcrm117Properties.getLibraryList());
		header.setLimpiarCache(afcrm117Properties.getLimpiarCache());
		header.setModuloRPG(afcrm117Properties.getModuloRPG());
		header.setPrograma(afcrm117Properties.getProgramaServiciosCategoria());
		header.setRutaPath(afcrm117Properties.getRutaPath());

		DinBodyAfcrm117Entrada dinBody = new DinBodyAfcrm117Entrada();
		Afcrm117Entrada afcrm117Entrada = new Afcrm117Entrada();
		afcrm117Entrada.setTipoIdentificacion(command.getDinBody().getTipoIdentificacion());
		afcrm117Entrada.setNumeroIdentificacion(command.getDinBody().getNumeroIdentificacion());
		afcrm117Entrada.setCodCategoriaServicio(command.getDinBody().getCodCategoriaServicio() == null ? "0" : command.getDinBody().getCodCategoriaServicio());
		afcrm117Entrada.setTipoPago(command.getDinBody().getTipoPago() == null ? "B" : command.getDinBody().getTipoPago());
		afcrm117Entrada.setCanal(command.getDinHeader().getCanalId().isBlank() || command.getDinHeader().getCanalId() == null ? "" : command.getDinHeader().getCanalId());
		afcrm117Entrada.setPortal(command.getDinHeader().getPortalId().isBlank() || command.getDinHeader().getPortalId() == null ? "" : command.getDinHeader().getPortalId());
		afcrm117Entrada.setTipoPantalla(StringExt.validarNulosString(command.getDinBody().getTipoPantalla()));
		dinBody.setAfcrm117Entrada(afcrm117Entrada);

		RequestAS400<DinBodyAfcrm117Entrada> request = new RequestAS400<>(header, dinBody);

		//TODO QUITAR
		String[] usuarios = generalProperties.getUsuarios().split(",");
		int getArrayIndex = Arrays.asList(usuarios).indexOf(command.getDinHeader().getUsuario());
		if(getArrayIndex < 0) {

			Response respuesta = conectorAs400ServiceCalidad.ejecutarAS400(StringExt.convertirObjetToString(request));
			return this.procesarRespuestaAS400(respuesta.readEntity(ObjectNode.class));

		}

		Response respuesta = conectorAs400Service.ejecutarAS400(StringExt.convertirObjetToString(request));

		return this.procesarRespuestaAS400(respuesta.readEntity(ObjectNode.class));
	}

	private ResponseAS400<DinBodyAfcrm117Salida> procesarRespuestaAS400(ObjectNode respuetasAS400)
			throws AbstractMsExcepcion {

		try {

			return mapper.readValue(respuetasAS400.toString(),
					new TypeReference<ResponseAS400<DinBodyAfcrm117Salida>>() {
					});

		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e);
		}

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/repository/ServiciosEstablecimientoRepository.java`

**Size**: 5,433 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.repository;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import javax.ws.rs.core.Response;

import ec.com.dinersclub.dddmodules.infrastructure.extensiones.GeneralProperties;
import org.eclipse.microprofile.rest.client.inject.RestClient;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model.Afcrm119Entrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model.DinBodyAfcrm119Entrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model.DinBodyAfcrm119Salida;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.Afcrm119Properties;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.StringExt;
import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyRequestServiciosEstablecimiento;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.ConectorAs400Service;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.ConectorAs400ServiceCalidad;
import ec.com.dinersclub.dto.FactoryAS400;
import ec.com.dinersclub.dto.HeaderAS400;
import ec.com.dinersclub.dto.RequestAS400;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

import java.util.Arrays;

@ApplicationScoped
public class ServiciosEstablecimientoRepository {

	@Inject
	@RestClient
	ConectorAs400Service conectorAs400Service;
	
	@Inject
	@RestClient
	ConectorAs400ServiceCalidad conectorAs400ServiceCalidad;

	@Inject
	Afcrm119Properties afcrm119Properties;

	@Inject
	GeneralProperties generalProperties;

	ObjectMapper mapper;

	public ServiciosEstablecimientoRepository() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	public ResponseAS400<DinBodyAfcrm119Salida> ejecutarAS400(RequestMs<DinBodyRequestServiciosEstablecimiento> command)
			throws AbstractMsExcepcion {

		HeaderAS400 header = new FactoryAS400().mapearDinHeader(command.getDinHeader());
		header.setComandoRPG(afcrm119Properties.getComandoRPG());
		header.setHostname(afcrm119Properties.getHostname());
		header.setLibraryList(afcrm119Properties.getLibraryList());
		header.setLimpiarCache(afcrm119Properties.getLimpiarCache());
		header.setModuloRPG(afcrm119Properties.getModuloRPG());
		header.setPrograma(afcrm119Properties.getProgramaServiciosEstablecimiento());
		header.setRutaPath(afcrm119Properties.getRutaPath());

		DinBodyAfcrm119Entrada dinBody = new DinBodyAfcrm119Entrada();
		Afcrm119Entrada afcrm119Entrada = new Afcrm119Entrada();
		afcrm119Entrada.setTipoIdentificacion(command.getDinBody().getTipoIdentificacion());
		afcrm119Entrada.setNumeroIdentificacion(command.getDinBody().getNumeroIdentificacion());
		afcrm119Entrada.setCodigoCategoria(command.getDinBody().getCodigoCategoria());
		afcrm119Entrada.setDescripcionCategoria(command.getDinBody().getDescripcionCategoria());
		afcrm119Entrada.setNombreServicio(command.getDinBody().getNombreServicio());
		afcrm119Entrada.setNumeroPaginas(command.getDinHeader().getPaginado().getNumPagActual() <= 0 ? "1" : String.valueOf(command.getDinHeader().getPaginado().getNumPagActual()));
		afcrm119Entrada.setCantidadRegistros(command.getDinHeader().getPaginado().getCantRegistros() <= 0 ? "10" : String.valueOf(command.getDinHeader().getPaginado().getCantRegistros()));
		afcrm119Entrada.setTipoPago(command.getDinBody().getTipoPago());
		afcrm119Entrada.setCodFuncionalidad(command.getDinBody().getCodFuncionalidad());
		afcrm119Entrada.setPortal(command.getDinHeader().getPortalId().isBlank() || command.getDinHeader().getPortalId() == null ? "" : command.getDinHeader().getPortalId());
		afcrm119Entrada.setCanal(command.getDinHeader().getCanalId().isBlank() || command.getDinHeader().getCanalId() == null ? "" : command.getDinHeader().getCanalId());
		afcrm119Entrada.setTipoPantalla(StringExt.validarNulosString(command.getDinBody().getTipoPantalla()));
		dinBody.setAfcrm119Entrada(afcrm119Entrada);

		RequestAS400<DinBodyAfcrm119Entrada> request = new RequestAS400<>(header, dinBody);

		//TODO QUITAR
		String[] usuarios = generalProperties.getUsuarios().split(",");
		int getArrayIndex = Arrays.asList(usuarios).indexOf(command.getDinHeader().getUsuario());
		if(getArrayIndex < 0) {

			Response respuesta = conectorAs400ServiceCalidad.ejecutarAS400(StringExt.convertirObjetToString(request));
			return this.procesarRespuestaAS400(respuesta.readEntity(ObjectNode.class));

		}

		Response respuesta = conectorAs400Service.ejecutarAS400(StringExt.convertirObjetToString(request));

		return this.procesarRespuestaAS400(respuesta.readEntity(ObjectNode.class));
	}

	private ResponseAS400<DinBodyAfcrm119Salida> procesarRespuestaAS400(ObjectNode respuetasAS400)
			throws AbstractMsExcepcion {

		try {

			return mapper.readValue(respuetasAS400.toString(),
					new TypeReference<ResponseAS400<DinBodyAfcrm119Salida>>() {
					});

		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e);
		}

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/repository/ServiciosSubCategoriaRepository.java`

**Size**: 5,595 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.repository;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;
import javax.ws.rs.core.Response;

import ec.com.dinersclub.dddmodules.infrastructure.extensiones.GeneralProperties;
import org.eclipse.microprofile.rest.client.inject.RestClient;

import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.DeserializationFeature;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.node.ObjectNode;

import ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model.Afcrm101Entrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model.DinBodyAfcrm101Entrada;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model.DinBodyAfcrm101Salida;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.Afcrm101Properties;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.StringExt;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyRequestServiciosSubCategoria;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.ConectorAs400Service;
import ec.com.dinersclub.dddmodules.infrastructure.proxy.ConectorAs400ServiceCalidad;
import ec.com.dinersclub.dto.FactoryAS400;
import ec.com.dinersclub.dto.HeaderAS400;
import ec.com.dinersclub.dto.RequestAS400;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.excepciones.MicroservicioExcepcion;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

import java.util.Arrays;

@ApplicationScoped
public class ServiciosSubCategoriaRepository {

	@Inject
	@RestClient
	ConectorAs400Service conectorAs400Service;
	
	@Inject
	@RestClient
	ConectorAs400ServiceCalidad conectorAs400ServiceCalidad;
	
	@Inject
	Afcrm101Properties afcrm101Properties;

	@Inject
	GeneralProperties generalProperties;

	ObjectMapper mapper;

	public ServiciosSubCategoriaRepository() {
		mapper = new ObjectMapper();
		mapper.configure(DeserializationFeature.FAIL_ON_UNKNOWN_PROPERTIES, false);
	}

	public ResponseAS400<DinBodyAfcrm101Salida> ejecutarAS400(RequestMs<DinBodyRequestServiciosSubCategoria> command)
			throws AbstractMsExcepcion {

		HeaderAS400 header = new FactoryAS400().mapearDinHeader(command.getDinHeader());
		header.setComandoRPG(afcrm101Properties.getComandoRPG());
		header.setHostname(afcrm101Properties.getHostname());
		header.setLibraryList(afcrm101Properties.getLibraryList());
		header.setLimpiarCache(afcrm101Properties.getLimpiarCache());
		header.setModuloRPG(afcrm101Properties.getModuloRPG());
		header.setPrograma(afcrm101Properties.getProgramaServiciosSubCategoria());
		header.setRutaPath(afcrm101Properties.getRutaPath());

		DinBodyAfcrm101Entrada dinBody = new DinBodyAfcrm101Entrada();
		Afcrm101Entrada afcrm101Entrada = new Afcrm101Entrada();
		afcrm101Entrada.setTipoIdentificacion(command.getDinBody().getTipoIdentificacion());
		afcrm101Entrada.setNumeroIdentificacion(command.getDinBody().getNumeroIdentificacion());
		afcrm101Entrada.setCodigoCategoria(command.getDinBody().getCodigoCategoria());
		afcrm101Entrada.setDescripcionCategoria(command.getDinBody().getDescripcionCategoria());
		afcrm101Entrada.setCodigoComercio(command.getDinBody().getCodigoComercio());
		afcrm101Entrada.setCodigoComercioBanred(command.getDinBody().getcodigoComercioBanred());
		afcrm101Entrada.setNombreComercio(command.getDinBody().getNombreComercio());
		afcrm101Entrada.setRucComercio(command.getDinBody().getRucComercio());
		afcrm101Entrada.setTipoPago(command.getDinBody().getTipoPago());
		//afcrm101Entrada.setNumeroPaginas(command.getDinHeader().getPaginado().getNumPagActual() <= 0 ? "1" : String.valueOf(command.getDinHeader().getPaginado().getNumPagActual()));
		//afcrm101Entrada.setCantidadRegistros(command.getDinHeader().getPaginado().getCantRegistros() <= 0 ? "10" : String.valueOf(command.getDinHeader().getPaginado().getCantRegistros()));
		afcrm101Entrada.setPortal(command.getDinHeader().getPortalId().isBlank() || command.getDinHeader().getPortalId() == null ? "" : command.getDinHeader().getPortalId());
		afcrm101Entrada.setCanal(command.getDinHeader().getCanalId().isBlank() || command.getDinHeader().getCanalId() == null ? "" : command.getDinHeader().getCanalId());
		afcrm101Entrada.setTipoPantalla(StringExt.validarNulosString(command.getDinBody().getTipoPantalla()));
		dinBody.setAfcrm101Entrada(afcrm101Entrada);

		RequestAS400<DinBodyAfcrm101Entrada> request = new RequestAS400<>(header, dinBody);

		//TODO QUITAR
		String[] usuarios = generalProperties.getUsuarios().split(",");
		int getArrayIndex = Arrays.asList(usuarios).indexOf(command.getDinHeader().getUsuario());
		if(getArrayIndex < 0) {

			Response respuesta = conectorAs400ServiceCalidad.ejecutarAS400(StringExt.convertirObjetToString(request));
			return this.procesarRespuestaAS400(respuesta.readEntity(ObjectNode.class));

		}

		Response respuesta = conectorAs400Service.ejecutarAS400(StringExt.convertirObjetToString(request));

		return this.procesarRespuestaAS400(respuesta.readEntity(ObjectNode.class));
	}

	private ResponseAS400<DinBodyAfcrm101Salida> procesarRespuestaAS400(ObjectNode respuetasAS400)
			throws AbstractMsExcepcion {

		try {

			return mapper.readValue(respuetasAS400.toString(),
					new TypeReference<ResponseAS400<DinBodyAfcrm101Salida>>() {
					});

		} catch (JsonProcessingException e) {
			throw new MicroservicioExcepcion(e);
		}

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/ServiciosCategoriaFiltroServiceImpl.java`

**Size**: 1,166 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcatfil.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.repository.IServiciosCategoriaFiltroRepository;
import ec.com.dinersclub.dddmodules.infrastructure.repository.ServiciosCategoriaFiltroRepository;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

@ApplicationScoped
public class ServiciosCategoriaFiltroServiceImpl implements IServiciosCategoriaFiltroRepository {

	@Inject
	ServiciosCategoriaFiltroRepository ServiciosCategoriaFiltroRepository;

	@Override
	public ResponseMs<DinBodyResponseServiciosCategoria> consultarServiciosCategoria(
			RequestMs<DinBodyRequestServiciosCategoria> command) throws AbstractMsExcepcion, IllegalAccessException {

		return ServiciosCategoriaFiltroRepository.ejecutarAS400(command);

	}

}

```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/ServiciosCategoriaServiceImpl.java`

**Size**: 5,204 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import java.util.List;
import java.util.stream.Collectors;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.Categorias;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyRequestServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservcat.model.DinBodyResponseServiciosCategoria;
import ec.com.dinersclub.dddmodules.domain.repository.IServiciosCategoriaRepository;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservcat.model.DinBodyAfcrm117Salida;
import ec.com.dinersclub.dddmodules.infrastructure.extensiones.Afcrm117Properties;
import ec.com.dinersclub.dddmodules.infrastructure.repository.ServiciosCategoriaRepository;
import ec.com.dinersclub.dto.ErrorMs;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

@ApplicationScoped
public class ServiciosCategoriaServiceImpl implements IServiciosCategoriaRepository {

	@Inject
	ServiciosCategoriaRepository ServiciosCategoriaRepository;

	@Inject
	Afcrm117Properties cswms011Properties;

	@Override
	public ResponseMs<DinBodyResponseServiciosCategoria> consultarServiciosCategoria(
			RequestMs<DinBodyRequestServiciosCategoria> command) throws AbstractMsExcepcion, IllegalAccessException {
		
		  
		if (command.getDinBody().getTipoPago() != null) {
			if(!command.getDinBody().getTipoPago().isBlank()) {
				
				if (!command.getDinBody().getTipoPago().equals("T") && 
						!command.getDinBody().getTipoPago().equals("I") &&
						!command.getDinBody().getTipoPago().equals("R") &&
						!command.getDinBody().getTipoPago().equals("B")) {
		
					throw new MicroservicioError("0003",
							"MS", "TipoPago no está dentro de los caracteres: T, I, R, B", "");
				}
				
			}
		}
		ResponseAS400<DinBodyAfcrm117Salida> conectorAS400Salida = ServiciosCategoriaRepository.ejecutarAS400(command);

		return this.datosCargarResponse(conectorAS400Salida, command);
	}

	private ResponseMs<DinBodyResponseServiciosCategoria> datosCargarResponse(
			ResponseAS400<DinBodyAfcrm117Salida> conectorAS400Salida,
			RequestMs<DinBodyRequestServiciosCategoria> command) throws AbstractMsExcepcion {

		ResponseMs<DinBodyResponseServiciosCategoria> responseMs = new ResponseMs<>(command.getDinHeader());

		responseMs.getDinHeader().setHoraTransaccion(conectorAS400Salida.getDinError().getFecha());

		if (conectorAS400Salida.getDinBody().getAfcrm117Salida().getCodigoError().trim().equalsIgnoreCase("")) {
			responseMs.setDinBody(this.armarBodyResponseServiciosCategoria(conectorAS400Salida));
			responseMs.setDinError(this.obtenerErrorDatosResponse(conectorAS400Salida, null, null));
		} else {

			throw new MicroservicioError(conectorAS400Salida.getDinBody().getAfcrm117Salida().getCodigoError(),
					"As400", conectorAS400Salida.getDinBody().getAfcrm117Salida().getMensajeError(), "");
		}

		return responseMs;

	}

	private DinBodyResponseServiciosCategoria armarBodyResponseServiciosCategoria(
			ResponseAS400<DinBodyAfcrm117Salida> conectorAS400Salida) {
		DinBodyResponseServiciosCategoria dinBodyResponseServiciosCategoria = new DinBodyResponseServiciosCategoria();

		dinBodyResponseServiciosCategoria.setListaCategorias(this.obtenerCategorias(conectorAS400Salida));

		return dinBodyResponseServiciosCategoria;
	}

	private List<Categorias> obtenerCategorias(ResponseAS400<DinBodyAfcrm117Salida> conectorAS400Salida) {
		return conectorAS400Salida.getDinBody().getAfcrm117Salida().getListaCategorias().stream()
				.map(m -> new Categorias(
						m.getCategoriaDatos().getCodigoCategoria(),
						m.getCategoriaDatos().getDescripcionCategoria(),
						m.getCategoriaDatos().getDescripcionLargaCategoria(),
						m.getCategoriaDatos().getLinkImagen()
					)
				).collect(Collectors.toList());
	}

	private ErrorMs obtenerErrorDatosResponse(ResponseAS400<DinBodyAfcrm117Salida> conectorAS400Salida,
			String codigoError, String mensajeError) {

		ErrorMs dinError = new ErrorMs();

		dinError.setTipo(conectorAS400Salida.getDinError().getTipo());
		dinError.setFecha(conectorAS400Salida.getDinError().getFecha());
		dinError.setOrigen(this.validarStringNulos(conectorAS400Salida.getDinError().getOrigen()));

		if (codigoError != null) {
			dinError.setCodigo(codigoError);
		} else {
			dinError.setCodigo(this.validarStringNulos(conectorAS400Salida.getDinError().getCodigo()));
		}

		dinError.setCodigoErrorProveedor(
				this.validarStringNulos(conectorAS400Salida.getDinError().getCodigoErrorProveedor()));

		if (mensajeError != null) {
			dinError.setMensaje(mensajeError);
		} else {
			dinError.setMensaje(this.validarStringNulos(conectorAS400Salida.getDinError().getMensaje()));
		}

		dinError.setDetalle(this.validarStringNulos(conectorAS400Salida.getDinError().getDetalle()));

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
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/ServiciosEstablecimientoServiceImpl.java`

**Size**: 6,376 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.consultaservest.model.Comercios;
import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyRequestServiciosEstablecimiento;
import ec.com.dinersclub.dddmodules.domain.consultaservest.model.DinBodyResponseServiciosEstablecimiento;
import ec.com.dinersclub.dddmodules.domain.repository.IServiciosEstablecimientoRepository;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservest.model.DinBodyAfcrm119Salida;
import ec.com.dinersclub.dddmodules.infrastructure.repository.ServiciosEstablecimientoRepository;
import ec.com.dinersclub.dto.ErrorMs;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

@ApplicationScoped
public class ServiciosEstablecimientoServiceImpl implements IServiciosEstablecimientoRepository {

	@Inject
	ServiciosEstablecimientoRepository ServiciosEstablecimientoRepository;

	@Override
	public ResponseMs<DinBodyResponseServiciosEstablecimiento> consultarServiciosEstablecimiento(
			RequestMs<DinBodyRequestServiciosEstablecimiento> command) throws AbstractMsExcepcion, IllegalAccessException {
		
		if (!command.getDinBody().getTipoPago().equals("T") && 
				!command.getDinBody().getTipoPago().equals("I") &&
				!command.getDinBody().getTipoPago().equals("R") &&
				!command.getDinBody().getTipoPago().equals("B")) {

			throw new MicroservicioError("0003",
					"MS", "TipoPago no está dentro de los caracteres: T, I, R, B", "");
		}

		ResponseAS400<DinBodyAfcrm119Salida> conectorAS400Salida = ServiciosEstablecimientoRepository.ejecutarAS400(command);

		return this.datosCargarResponse(conectorAS400Salida,command);
	}

	private ResponseMs<DinBodyResponseServiciosEstablecimiento> datosCargarResponse(
			ResponseAS400<DinBodyAfcrm119Salida> conectorAS400Salida,
			RequestMs<DinBodyRequestServiciosEstablecimiento> command) throws AbstractMsExcepcion {

		ResponseMs<DinBodyResponseServiciosEstablecimiento> responseMs = new ResponseMs<>(command.getDinHeader());

		responseMs.getDinHeader().setHoraTransaccion(conectorAS400Salida.getDinError().getFecha());

		if (conectorAS400Salida.getDinBody().getAfcrm119Salida().getCodigoError().trim().equalsIgnoreCase("")) {

			responseMs.setDinBody(this.armarBodyResponseServiciosEstablecimiento(conectorAS400Salida));
			responseMs.setDinError(this.obtenerErrorDatosResponse(conectorAS400Salida, null, null));

		} else if(conectorAS400Salida.getDinBody().getAfcrm119Salida().getCodigoError().trim().equalsIgnoreCase("000005")) {

			responseMs.setDinBody(this.armarBodyResponseServiciosEstablecimientoNull());
			responseMs.setDinError(this.obtenerErrorDatosResponseNull());

		} else {

			throw new MicroservicioError(conectorAS400Salida.getDinBody().getAfcrm119Salida().getCodigoError(), "As400", conectorAS400Salida.getDinBody().getAfcrm119Salida().getMensajeError(), "");

		}

		return responseMs;

	}

	private DinBodyResponseServiciosEstablecimiento armarBodyResponseServiciosEstablecimiento(
			ResponseAS400<DinBodyAfcrm119Salida> conectorAS400Salida) {
		DinBodyResponseServiciosEstablecimiento dinBodyResponseServiciosEstablecimiento = new DinBodyResponseServiciosEstablecimiento();

		dinBodyResponseServiciosEstablecimiento.setListaComercios(this.obtenerEstablecimientos(conectorAS400Salida));

		return dinBodyResponseServiciosEstablecimiento;
	}

	private List<Comercios> obtenerEstablecimientos(ResponseAS400<DinBodyAfcrm119Salida> conectorAS400Salida) {
		return conectorAS400Salida.getDinBody().getAfcrm119Salida().getListaComercios().stream()
				.map(m -> new Comercios(
						m.getComercioDatos().getRucComercio(),
						m.getComercioDatos().getCodigoComercio(),
						m.getComercioDatos().getCodigoComercioBanred(),
						m.getComercioDatos().getNombreComercio(),
						m.getComercioDatos().getDescripcionComercio(),
						m.getComercioDatos().getCodigoCategoria(),
						m.getComercioDatos().getDescripcionCategoria(),
						m.getComercioDatos().getUrlImagen(),
						m.getComercioDatos().getTipoPago()
					)
				).collect(Collectors.toList());
	}

	private ErrorMs obtenerErrorDatosResponse(ResponseAS400<DinBodyAfcrm119Salida> conectorAS400Salida,
			String codigoError, String mensajeError) {

		ErrorMs dinError = new ErrorMs();

		dinError.setTipo(conectorAS400Salida.getDinError().getTipo());
		dinError.setFecha(conectorAS400Salida.getDinError().getFecha());
		dinError.setOrigen(this.validarStringNulos(conectorAS400Salida.getDinError().getOrigen()));

		if (codigoError != null) {
			dinError.setCodigo(codigoError);
		} else {
			dinError.setCodigo(this.validarStringNulos(conectorAS400Salida.getDinError().getCodigo()));
		}

		dinError.setCodigoErrorProveedor(
				this.validarStringNulos(conectorAS400Salida.getDinError().getCodigoErrorProveedor()));

		if (mensajeError != null) {
			dinError.setMensaje(mensajeError);
		} else {
			dinError.setMensaje(this.validarStringNulos(conectorAS400Salida.getDinError().getMensaje()));
		}

		dinError.setDetalle(this.validarStringNulos(conectorAS400Salida.getDinError().getDetalle()));

		return dinError;

	}

	private String validarStringNulos(String valor) {

		if (valor == null) {
			return "";
		}

		return valor.trim();
	}

	private DinBodyResponseServiciosEstablecimiento armarBodyResponseServiciosEstablecimientoNull() {

		DinBodyResponseServiciosEstablecimiento dinBodyResponseServiciosEstablecimiento = new DinBodyResponseServiciosEstablecimiento();
		dinBodyResponseServiciosEstablecimiento.setListaComercios(new ArrayList<>());

		return dinBodyResponseServiciosEstablecimiento;

	}

	private ErrorMs obtenerErrorDatosResponseNull() {

		ErrorMs dinError = new ErrorMs();

		dinError.setTipo("N");
		dinError.setFecha("");
		dinError.setOrigen("MS");

		dinError.setCodigo(this.validarStringNulos("0000"));

		dinError.setCodigoErrorProveedor(
				this.validarStringNulos(""));

		dinError.setMensaje("Consulta Satisfactoria");

		dinError.setDetalle(this.validarStringNulos(""));

		return dinError;

	}

}
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/java/ec/com/dinersclub/dddmodules/infrastructure/service/ServiciosSubCategoriaServiceImpl.java`

**Size**: 5,529 characters

```java
package ec.com.dinersclub.dddmodules.infrastructure.service;

import java.util.List;
import java.util.stream.Collectors;

import javax.enterprise.context.ApplicationScoped;
import javax.inject.Inject;

import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyRequestServiciosSubCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.DinBodyResponseServiciosSubCategoria;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.Servicios;
import ec.com.dinersclub.dddmodules.domain.consultaservsubcat.model.Marcas;
import ec.com.dinersclub.dddmodules.domain.repository.IServiciosSubCategoriaRepository;
import ec.com.dinersclub.dddmodules.infrastructure.consultaservsubcat.model.DinBodyAfcrm101Salida;
import ec.com.dinersclub.dddmodules.infrastructure.repository.ServiciosSubCategoriaRepository;
import ec.com.dinersclub.dto.ErrorMs;
import ec.com.dinersclub.dto.RequestMs;
import ec.com.dinersclub.dto.ResponseAS400;
import ec.com.dinersclub.dto.ResponseMs;
import ec.com.dinersclub.excepciones.MicroservicioError;
import ec.com.dinersclub.excepciones.interfaces.AbstractMsExcepcion;

@ApplicationScoped
public class ServiciosSubCategoriaServiceImpl implements IServiciosSubCategoriaRepository {

	@Inject
	ServiciosSubCategoriaRepository ServiciosSubCategoriaRepository;

	@Override
	public ResponseMs<DinBodyResponseServiciosSubCategoria> consultarServiciosSubCategoria(
			RequestMs<DinBodyRequestServiciosSubCategoria> command) throws AbstractMsExcepcion, IllegalAccessException {
		
		if (!command.getDinBody().getTipoPago().equals("T") && 
				!command.getDinBody().getTipoPago().equals("I") &&
				!command.getDinBody().getTipoPago().equals("R") &&
				!command.getDinBody().getTipoPago().equals("B")) {

			throw new MicroservicioError("0003",
					"MS", "TipoPago no está dentro de los caracteres: T, I, R, B", "");
		}

		ResponseAS400<DinBodyAfcrm101Salida> conectorAS400Salida = ServiciosSubCategoriaRepository.ejecutarAS400(command);

		return this.datosCargarResponse(conectorAS400Salida, command);
	}

	private ResponseMs<DinBodyResponseServiciosSubCategoria> datosCargarResponse(
			ResponseAS400<DinBodyAfcrm101Salida> conectorAS400Salida,
			RequestMs<DinBodyRequestServiciosSubCategoria> command) throws AbstractMsExcepcion {

		ResponseMs<DinBodyResponseServiciosSubCategoria> responseMs = new ResponseMs<>(command.getDinHeader());

		responseMs.getDinHeader().setHoraTransaccion(conectorAS400Salida.getDinError().getFecha());

		if (conectorAS400Salida.getDinBody().getAfcrm101Salida().getCodigoError().trim().equalsIgnoreCase("")) {
			responseMs.setDinBody(this.armarBodyResponseServiciosSubCategoria(conectorAS400Salida));
			responseMs.setDinError(this.obtenerErrorDatosResponse(conectorAS400Salida, null, null));
		} else {
			throw new MicroservicioError(conectorAS400Salida.getDinBody().getAfcrm101Salida().getCodigoError(),
					"As400", conectorAS400Salida.getDinBody().getAfcrm101Salida().getMensajeError(), "");
		}

		return responseMs;

	}

	private DinBodyResponseServiciosSubCategoria armarBodyResponseServiciosSubCategoria(
			ResponseAS400<DinBodyAfcrm101Salida> conectorAS400Salida) {
		DinBodyResponseServiciosSubCategoria dinBodyResponseServiciosSubCategoria = new DinBodyResponseServiciosSubCategoria();

		dinBodyResponseServiciosSubCategoria.setListaServicios(this.obtenerServicios(conectorAS400Salida));

		return dinBodyResponseServiciosSubCategoria;
	}

	private List<Servicios> obtenerServicios(ResponseAS400<DinBodyAfcrm101Salida> conectorAS400Salida) {
		return conectorAS400Salida.getDinBody().getAfcrm101Salida().getListaServicios().stream()
				.map(m -> new Servicios(
						m.getServicioDatos().getCodigoServicio(),
						m.getServicioDatos().getCodigoServicioBanred(),
						m.getServicioDatos().getDescripcionServicio(),
						m.getServicioDatos().getIdFormulario(),
						m.getServicioDatos().getUrlImagen(),
						m.getServicioDatos().getTipoPago(),
						m.getServicioDatos().getFechaDiaHabil(),
						m.getServicioDatos().getHoraMaximaCargarArchivo(),
						m.getServicioDatos().getListaMarcas().stream().map(marca -> new Marcas(
								marca.getMarcaDatos().getCodigoEntidad(),
								marca.getMarcaDatos().getCodigoMarca(),
								marca.getMarcaDatos().getEsCuentaDiners()
							)
						).collect(Collectors.toList())
					)
				).collect(Collectors.toList());
	}

	private ErrorMs obtenerErrorDatosResponse(ResponseAS400<DinBodyAfcrm101Salida> conectorAS400Salida,
			String codigoError, String mensajeError) {

		ErrorMs dinError = new ErrorMs();

		dinError.setTipo(conectorAS400Salida.getDinError().getTipo());
		dinError.setFecha(conectorAS400Salida.getDinError().getFecha());
		dinError.setOrigen(this.validarStringNulos(conectorAS400Salida.getDinError().getOrigen()));

		if (codigoError != null) {
			dinError.setCodigo(codigoError);
		} else {
			dinError.setCodigo(this.validarStringNulos(conectorAS400Salida.getDinError().getCodigo()));
		}

		dinError.setCodigoErrorProveedor(
				this.validarStringNulos(conectorAS400Salida.getDinError().getCodigoErrorProveedor()));

		if (mensajeError != null) {
			dinError.setMensaje(mensajeError);
		} else {
			dinError.setMensaje(this.validarStringNulos(conectorAS400Salida.getDinError().getMensaje()));
		}

		dinError.setDetalle(this.validarStringNulos(conectorAS400Salida.getDinError().getDetalle()));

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
### 📝 `infrastructure/src/main/resources/META-INF/microprofile-config-dev.properties`

**Size**: 2,773 characters

```text
# Configuración para llamar servicio rest del conector AS400
conectorAs400-api/mp-rest/url=https://msc-conector-as400-gestor-dev-dinersclub-migracion-dev.apps.din-ros-can-dev.9gqx.p1.openshiftapps.com/api
conectorAs400-api/mp-rest/scope=javax.inject.Singleton
conectorAs400-api/mp-rest/connectTimeout=60000
conectorAs400-api/mp-rest/hostnameVerifier=io.quarkus.restclient.NoopHostnameVerifier

conectorAs400-apiCal/mp-rest/url=${AS_400_URL}
conectorAs400-apiCal/mp-rest/scope=javax.inject.Singleton
conectorAs400-apiCal/mp-rest/connectTimeout=${AS_400_TIMEOUT}
conectorAs400-apiCal/mp-rest/hostnameVerifier=io.quarkus.restclient.NoopHostnameVerifier

quarkus.tls.trust-all=true
quarkus.ssl.native=true

# Configuración para llamar conector AS400 con el programa AFCRM117.
as400.afcrm117.comandoRPG=LIBDCDN
as400.afcrm117.hostname=myISeries
as400.afcrm117.libraryList=LIBOBJ,DVMCOMUN
as400.afcrm117.limpiarCache=0
as400.afcrm117.moduloRPG=BAFCRM117
as400.afcrm117.rutaPath=/QSYS.LIB/LIBOBJ.LIB/BAFCRM117.SRVPGM
as400.afcrm117.ServiciosCategoria.programa=LISTARCATHUB
as400.afcrm117.ServiciosCategoriaFiltro.programa=LISTARCATHUB

# Configuración para llamar conector AS400 con el programa AFCRM119.
as400.afcrm119.comandoRPG=LIBDCDN
as400.afcrm119.hostname=myISeries
as400.afcrm119.libraryList=LIBOBJ,DVMCOMUN
as400.afcrm119.limpiarCache=0
as400.afcrm119.moduloRPG=BAFCRM119
as400.afcrm119.rutaPath=/QSYS.LIB/LIBOBJ.LIB/BAFCRM119.SRVPGM
as400.afcrm119.ServiciosEstablecimiento.programa=PRLISTARESTABLHUB

# Configuración para llamar conector AS400 con el programa AFCRM101.
as400.afcrm101.comandoRPG=LIBDCDN
as400.afcrm101.hostname=myISeries
as400.afcrm101.libraryList=LIBOBJ,DVMCOMUN
as400.afcrm101.limpiarCache=0
as400.afcrm101.moduloRPG=BAFCRM101
as400.afcrm101.rutaPath=/QSYS.LIB/LIBOBJ.LIB/BAFCRM101.SRVPGM
as400.afcrm101.ServiciosSubCategoria.programa=ServActivosHUB
as400.afcrm101.usuarios=${USUARIOS_CONF}

# Configuración para llamar conector AS400 con el programa AFCRM119.
as400.bafcrm119.comandoRPG=LIBDCDN
as400.bafcrm119.hostname=myISeries
as400.bafcrm119.libraryList=LIBOBJ,DVMCOMUN
as400.bafcrm119.limpiarCache=0
as400.bafcrm119.moduloRPG=BAFCRM119
as400.bafcrm119.rutaPath=/QSYS.LIB/LIBOBJ.LIB/BAFCRM119.SRVPGM
as400.bafcrm119.ServiciosCategoriaFiltro.programa=PRLISTESTBSERHUB

# Configures the AMQP broker credentials, AMQP assigned port number is 5672 or 5671 for AMQPS (TLS/SSL encrypted AMQP).
amqp-host=${MQ_HOST}
amqp-port=${MQ_PORT}
amqp-username=${MQ_USER}
amqp-password=${MQ_PASSWORD}

quarkus.reactive-messaging.health.enabled=${FLAG_HEALTH_CHECK:false}

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola para LOGS)
mp.messaging.outgoing.audit-out.connector=smallrye-amqp
mp.messaging.outgoing.audit-out.address=audit
```

---

File ends here
File starts here
### 📝 `infrastructure/src/main/resources/META-INF/microprofile-config-test.properties`

**Size**: 2,672 characters

```text
# Configuración para llamar servicio rest del conector AS400
conectorAs400-api/mp-rest/url=https://msc-conector-as400-gestor-dinersclub-migracion-dev.apps.din-ros-can-dev.9gqx.p1.openshiftapps.com/api
conectorAs400-api/mp-rest/scope=javax.inject.Singleton
conectorAs400-api/mp-rest/connectTimeout=60000
conectorAs400-api/mp-rest/hostnameVerifier=io.quarkus.restclient.NoopHostnameVerifier

conectorAs400-apiCal/mp-rest/url=${AS_400_URL}
conectorAs400-apiCal/mp-rest/scope=javax.inject.Singleton
conectorAs400-apiCal/mp-rest/connectTimeout=60000
conectorAs400-apiCal/mp-rest/hostnameVerifier=io.quarkus.restclient.NoopHostnameVerifier
quarkus.tls.trust-all=true
quarkus.ssl.native=true

# Configuración para llamar conector AS400 con el programa AFCRM117.
as400.afcrm117.comandoRPG=LIBDCDN
as400.afcrm117.hostname=myISeries
as400.afcrm117.libraryList=LIBOBJ,DVMCOMUN
as400.afcrm117.limpiarCache=0
as400.afcrm117.moduloRPG=AFCRM117
as400.afcrm117.rutaPath=/QSYS.LIB/LIBOBJ.LIB/AFCRM117.SRVPGM
as400.afcrm117.ServiciosCategoria.programa=LISTARCATHUB
as400.afcrm117.ServiciosCategoriaFiltro.programa=LISTARCATHUB

# Configuración para llamar conector AS400 con el programa AFCRM119.
as400.afcrm119.comandoRPG=LIBDCDN
as400.afcrm119.hostname=myISeries
as400.afcrm119.libraryList=LIBOBJ,DVMCOMUN
as400.afcrm119.limpiarCache=0
as400.afcrm119.moduloRPG=AFCRM119
as400.afcrm119.rutaPath=/QSYS.LIB/LIBOBJ.LIB/AFCRM119.SRVPGM
as400.afcrm119.ServiciosEstablecimiento.programa=PRLISTARESTABLECIMIE

# Configuración para llamar conector AS400 con el programa AFCRM101.
as400.afcrm101.comandoRPG=LIBDCDN
as400.afcrm101.hostname=myISeries
as400.afcrm101.libraryList=LIBOBJ,DVMCOMUN
as400.afcrm101.limpiarCache=0
as400.afcrm101.moduloRPG=AFCRM101
as400.afcrm101.rutaPath=/QSYS.LIB/LIBOBJ.LIB/AFCRM101.SRVPGM
as400.afcrm101.ServiciosSubCategoria.programa=ListarServicios


# Configuración para llamar conector AS400 con el programa AFCRM119.
as400.bafcrm119.comandoRPG=LIBDCDN
as400.bafcrm119.hostname=myISeries
as400.bafcrm119.libraryList=LIBOBJ,DVMCOMUN
as400.bafcrm119.limpiarCache=0
as400.bafcrm119.moduloRPG=BAFCRM119
as400.bafcrm119.rutaPath=/QSYS.LIB/LIBOBJ.LIB/BAFCRM119.SRVPGM
as400.bafcrm119.ServiciosCategoriaFiltro.programa=PRLISTESTBSERHUB

# Configures the AMQP broker credentials, AMQP assigned port number is 5672 or 5671 for AMQPS (TLS/SSL encrypted AMQP).
amqp-host=localhost
amqp-port=5672
amqp-username=admin
amqp-password=admin

quarkus.reactive-messaging.health.enabled=false

# Configuring the outgoing channel (writing to AMQP ANYCAST) (Poner en la cola para LOGS)
mp.messaging.outgoing.audit-out.connector=smallrye-amqp
mp.messaging.outgoing.audit-out.address=audit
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
### 📝 `openshift/bk/msd-pro-pag-servcategoria-consulta-gsf.yaml`

**Size**: 3,695 characters

```yaml
apiVersion: v1
data:
  ejemplos_establecimientos: '{"1725437618":{"listaComercios":[{"rucComercio":"1791717678001","codigoComercio":"84","codigoComercioBanred":"645","nombreComercio":"PRUEBAS","descripcionComercio":"Establecimiento
    de pruebas","codigoCategoria":"86","descripcionCategoria":"COMITE DE MEJORAS","urlImagen":"","tipoPago":"O"},{"rucComercio":"1791717678001","codigoComercio":"86","codigoComercioBanred":"647","nombreComercio":"COMERCIO","descripcionComercio":"Comercio
    de pruebas","codigoCategoria":"86","descripcionCategoria":"COMERCIO","urlImagen":"\/usrsftpmobile\/contenido\/imagenes\/CLNTECMK00002961.png","tipoPago":"A"}]},"1750301986":{"listaComercios":[{"rucComercio":"1791717678001","codigoComercio":"84","codigoComercioBanred":"645","nombreComercio":"PRUEBAS","descripcionComercio":"Establecimiento
    de pruebas","codigoCategoria":"86","descripcionCategoria":"COMITE DE MEJORAS","urlImagen":"","tipoPago":"O"}]},"0500003363":{"listaComercios":[{"rucComercio":"1791717678001","codigoComercio":"86","codigoComercioBanred":"647","nombreComercio":"COMERCIO","descripcionComercio":"Comercio
    de pruebas","codigoCategoria":"86","descripcionCategoria":"COMERCIO","urlImagen":"\/usrsftpmobile\/contenido\/imagenes\/CLNTECMK00002961.png","tipoPago":"A"}]},"0401174834":{"errores":{"codigo":"9999","mensaje":"No
    existen Datos"}}}'
  ejemplos_subcategorias: '{"0500003363":{"listaServicios":[{"codigoServicio":"45","codigoServicioBanred":"648","descripcionServicio":"Movistar","idFormulario":"","urlImagen":"","tipoPago":"B","fechaDiaHabil":"","horaMaximaCargarArchivo":"","listaMarcas":[{"codigoEntidad":"DC","codigoMarca":"DN","esCuentaDiners":"Si"}]}]},"1750301986":{"listaServicios":[{"codigoServicio":"codigoServicio","descripcionServicio":"descripcionServicio","idFormulario":"idFormulario","urlImagen":"urlImagen","tipoPago":"B","fechaDiaHabil":"fechaDiaHabil","horaMaximaCargarArchivo":"horaMaximaCargarArchivo","listaMarcas":null}]},"1725437618":{"listaServicios":[{"codigoServicio":"codigoServicio","descripcionServicio":"descripcionServicio","idFormulario":"idFormulario","urlImagen":"urlImagen","tipoPago":"B","fechaDiaHabil":"fechaDiaHabil","horaMaximaCargarArchivo":"horaMaximaCargarArchivo","listaMarcas":[{"codigoEntidad":"codigoEntidad1","codigoMarca":"codigoMarca1","esCuentaDiners":"esCuentaDiners1"},{"codigoEntidad":"codigoEntidad2","codigoMarca":"codigoMarca2","esCuentaDiners":"esCuentaDiners2"},{"codigoEntidad":"codigoEntidad3","codigoMarca":"codigoMarca3","esCuentaDiners":"esCuentaDiners3"}]},{"codigoServicio":"codigoServicio2","descripcionServicio":"descripcionServicio2","idFormulario":"idFormulario2","urlImagen":"urlImagen2","tipoPago":"B2","fechaDiaHabil":"fechaDiaHabil2","horaMaximaCargarArchivo":"horaMaximaCargarArchivo2","listaMarcas":[]}]},"0401174834":{"errores":{"codigo":"9999","mensaje":"No
    existen Datos"}}}'
  flag.healthcheck: "false"
  usuarios: 0102156585001,JACKSONC1991,USRADMINIS0001,TIERRACANELA6,DAPHUSER3,AMARTIN1,SCESPEDES,USRPJBE0001,PJUSUARIO1,PRUEBAMAY1,CANDELAYSON1,CANDELAYSON2,ANIELACT008,CANDELAYSON6,YAMILE34,FloresOrtrga1,JACKMARCG1991,CANDELAYSON32,UserWhats3
kind: ConfigMap
metadata:
  creationTimestamp: "2023-02-13T20:06:38Z"
  managedFields:
  - apiVersion: v1
    fieldsType: FieldsV1
    fieldsV1:
      f:data:
        .: {}
        f:ejemplos_establecimientos: {}
        f:ejemplos_subcategorias: {}
        f:flag.healthcheck: {}
        f:usuarios: {}
    manager: Mozilla
    operation: Update
    time: "2023-02-22T14:26:29Z"
  name: msd-pro-pag-servcategoria-consulta
  namespace: dinersclub-migracion-gsf
  resourceVersion: "654560538"
  uid: eb346346-fada-4ae6-bd63-f13d3286e6d2

```

---

File ends here
File starts here
### 📝 `openshift/configmap.cal.yaml`

**Size**: 209 characters

```yaml
kind: ConfigMap
apiVersion: v1
metadata:
  name: msd-pro-pag-servcategoria-consulta
  namespace: dinersclub-migracion-cal
data:
  flag.healthcheck: 'false'
  usuarios: 'jsmpjorndY7vcVzt2k!,jsmpjorndY7vcVzt2h!'
```

---

File ends here
File starts here
### 📝 `openshift/configmap.dev.yaml`

**Size**: 209 characters

```yaml
kind: ConfigMap
apiVersion: v1
metadata:
  name: msd-pro-pag-servcategoria-consulta
  namespace: dinersclub-migracion-dev
data:
  flag.healthcheck: 'false'
  usuarios: 'jsmpjorndY7vcVzt2k!,jsmpjorndY7vcVzt2h!'
```

---

File ends here
File starts here
### 📝 `openshift/configmap.gsf.yaml`

**Size**: 209 characters

```yaml
kind: ConfigMap
apiVersion: v1
metadata:
  name: msd-pro-pag-servcategoria-consulta
  namespace: dinersclub-migracion-gsf
data:
  flag.healthcheck: 'false'
  usuarios: 'jsmpjorndY7vcVzt2k!,jsmpjorndY7vcVzt2h!'
```

---

File ends here
File starts here
### 📝 `openshift/configmap.prod.yaml`

**Size**: 203 characters

```yaml
kind: ConfigMap
apiVersion: v1
metadata:
  name: msd-pro-pag-servcategoria-consulta
  namespace: din-microservicios
data:
  flag.healthcheck: 'false'
  usuarios: 'jsmpjorndY7vcVzt2k!,jsmpjorndY7vcVzt2h!'
```

---

File ends here
File starts here
### 📝 `openshift/template-prod.yaml`

**Size**: 6,468 characters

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
                    name: msd-pro-pag-servcategoria-consulta
                    key: flag.healthcheck
                - name: USUARIOS_CONF
                  valueFrom:
                    configMapKeyRef:
                      name: msd-pro-pag-servcategoria-consulta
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

**Size**: 6,240 characters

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

**Size**: 6,984 characters

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0"
	xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
	xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 https://maven.apache.org/xsd/maven-4.0.0.xsd">
	<modelVersion>4.0.0</modelVersion>
	<groupId>ec.com.dinersclub.dddmodules</groupId>
	<artifactId>msd-pro-pag-servcategoria-consulta</artifactId>
	<version>0.0.0</version>
	<name>msd-pro-pag-servcategoria-consulta</name>
	<description>Microservicio para la consulta de informacion de Categorias, Establecimientos y Subcategorias</description>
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
			<groupId>ec.com.dinersclub.dto</groupId>
			<artifactId>microservicios-negocio</artifactId>
			<version>1.1.2-SNAPSHOT</version>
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
			<version>0.0.1-SNAPSHOT</version>
		</dependency>
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-smallrye-reactive-messaging-amqp</artifactId>
		</dependency>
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
			<artifactId>quarkus-smallrye-health</artifactId>
		</dependency>
		<!-- OpenTelemetry "Core" Components -->
		
		<dependency>
			<groupId>io.quarkus</groupId>
			<artifactId>quarkus-grpc</artifactId>
		</dependency>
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
						<java.util.logging.manager>org.jboss.logmanager.LogManager</java.util.logging.manager>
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
										<native.image.path>${project.build.directory}/${project.build.finalName}-runner</native.image.path>
										<java.util.logging.manager>org.jboss.logmanager.LogManager</java.util.logging.manager>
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