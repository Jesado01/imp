# Directory Content: IntegracionWSConsultaMovimientosVales

Generated on: 2025-09-18 16:41:46

## 📊 Metadata

- **Total Documents**: 40
- **Processed Text Files**: 40
- **Skipped Files**: 0
- **Error Files**: 0
- **Total Characters**: 195,922
- **Encoding Used**: utf-8

### File Types Breakdown

- **.xsd**: 18 files
- **.subflow**: 4 files
- **.esql**: 4 files
- **.descriptor**: 4 files
- **.loadrule**: 4 files
- **.wsdl**: 4 files
- **.msgflow**: 2 files

### 🤖 LLM Text Detection Results

File extensions analyzed by LLM for text readability:

**Text-readable extensions found:**
- .descriptor
- .esql
- .loadrule
- .msgflow
- .subflow
- .wsdl
- .xsd

## 📁 Directory Structure

```
IntegracionWSConsultaMovimientosVales/
├── IntegracionWSConsultaMovimientosVales
│   ├── com
│   │   └── diners
│   │       └── wsconsultamovimientovales
│   │           ├── ConsultaMovimientosVales.subflow (7.1KB)
│   │           ├── ConsultaMovimientosVales_ProcesarEntrada.esql (10.3KB)
│   │           ├── GeneracionErrores.subflow (3.5KB)
│   │           ├── GeneracionErrores_IdentificarError.esql (1.0KB)
│   │           └── WSConsultaMovimientosVales.msgflow (6.1KB)
│   ├── IBMdefined
│   │   ├── org
│   │   │   ├── w3
│   │   │   │   └── www
│   │   │   │       └── xml
│   │   │   │           └── _1998
│   │   │   │               └── namespace
│   │   │   │                   └── xml.xsd (2.9KB)
│   │   │   └── xmlsoap
│   │   │       └── schemas
│   │   │           └── soap
│   │   │               └── envelope
│   │   │                   └── soapenv11.xsd (7.1KB)
│   │   └── soap.xsd (6.0KB)
│   ├── application.descriptor (312.0B)
│   ├── IntegracionWSConsultaMovimientosVales.loadrule (997.0B)
│   ├── IntegracionWSConsultaMovimientosVales.wsdl (3.8KB)
│   └── IntegracionWSConsultaMovimientosVales_InlineSchema1.xsd (13.7KB)
└── IntegracionWSConsultaMovimientosValeslib
    ├── IBMdefined
    │   ├── org
    │   │   ├── w3
    │   │   │   └── www
    │   │   │       └── xml
    │   │   │           └── _1998
    │   │   │               └── namespace
    │   │   │                   └── xml.xsd (2.9KB)
    │   │   └── xmlsoap
    │   │       └── schemas
    │   │           └── soap
    │   │               └── envelope
    │   │                   └── soapenv11.xsd (7.1KB)
    │   └── soap.xsd (6.0KB)
    ├── IntegracionWSConsolidadoVales.wsdl (3.5KB)
    ├── IntegracionWSConsolidadoVales.xsd (693.0B)
    ├── IntegracionWSConsolidadoVales_InlineSchema1.xsd (13.7KB)
    ├── IntegracionWSConsultaMovimientosValeslib.loadrule (682.0B)
    └── library.descriptor (375.0B)
```

## 📄 File Contents

File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/IBMdefined/org/w3/www/xml/_1998/namespace/xml.xsd`

**Size**: 2,890 characters

```xml
<?xml version='1.0'?>
<!-- DOCTYPE has been removed from this copy -->
<xs:schema targetNamespace="http://www.w3.org/XML/1998/namespace" xmlns:xs="http://www.w3.org/2001/XMLSchema" xml:lang="en">

 <xs:annotation>
  <xs:documentation>
   See http://www.w3.org/XML/1998/namespace.html and
   http://www.w3.org/TR/REC-xml for information about this namespace.
  </xs:documentation>
 </xs:annotation>

 <xs:annotation>
  <xs:documentation>This schema defines attributes and an attribute group
        suitable for use by
        schemas wishing to allow xml:base, xml:lang or xml:space attributes
        on elements they define.

        To enable this, such a schema must import this schema
        for the XML namespace, e.g. as follows:
        &lt;schema . . .>
         . . .
         &lt;import namespace="http://www.w3.org/XML/1998/namespace"
                    schemaLocation="http://www.w3.org/2001/03/xml.xsd"/>

        Subsequently, qualified reference to any of the attributes
        or the group defined below will have the desired effect, e.g.

        &lt;type . . .>
         . . .
         &lt;attributeGroup ref="xml:specialAttrs"/>
 
         will define a type which will schema-validate an instance
         element with any of those attributes</xs:documentation>
 </xs:annotation>

 <xs:annotation>
  <xs:documentation>In keeping with the XML Schema WG's standard versioning
   policy, this schema document will persist at
   http://www.w3.org/2001/03/xml.xsd.
   At the date of issue it can also be found at
   http://www.w3.org/2001/xml.xsd.
   The schema document at that URI may however change in the future,
   in order to remain compatible with the latest version of XML Schema
   itself.  In other words, if the XML Schema namespace changes, the version
   of this document at
   http://www.w3.org/2001/xml.xsd will change
   accordingly; the version at
   http://www.w3.org/2001/03/xml.xsd will not change.
  </xs:documentation>
 </xs:annotation>

 <xs:attribute name="lang" type="xs:language">
  <xs:annotation>
   <xs:documentation>In due course, we should install the relevant ISO 2- and 3-letter
         codes as the enumerated possible values . . .</xs:documentation>
  </xs:annotation>
 </xs:attribute>

 <xs:attribute name="space" default="preserve">
  <xs:simpleType>
   <xs:restriction base="xs:NCName">
    <xs:enumeration value="default"/>
    <xs:enumeration value="preserve"/>
   </xs:restriction>
  </xs:simpleType>
 </xs:attribute>

 <xs:attribute name="base" type="xs:anyURI">
  <xs:annotation>
   <xs:documentation>See http://www.w3.org/TR/xmlbase/ for
                     information about this attribute.</xs:documentation>
  </xs:annotation>
 </xs:attribute>

 <xs:attributeGroup name="specialAttrs">
  <xs:attribute ref="xml:base"/>
  <xs:attribute ref="xml:lang"/>
  <xs:attribute ref="xml:space"/>
 </xs:attributeGroup>

</xs:schema>

```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/IBMdefined/org/xmlsoap/schemas/soap/envelope/soapenv11.xsd`

**Size**: 7,130 characters

```xml
<?xml version='1.0' encoding='UTF-8' ?>

<!-- Schema for the SOAP/1.1 envelope

Portions © 2001 DevelopMentor. 
© 2001 W3C (Massachusetts Institute of Technology, Institut National de Recherche en Informatique et en Automatique, Keio University). All Rights Reserved.  
 
This document is governed by the W3C Software License [1] as described in the FAQ [2].
[1] http://www.w3.org/Consortium/Legal/copyright-software-19980720
[2] http://www.w3.org/Consortium/Legal/IPR-FAQ-20000620.html#DTD 
By obtaining, using and/or copying this work, you (the licensee) agree that you have read, understood, and will comply with the following terms and conditions:

Permission to use, copy, modify, and distribute this software and its documentation, with or without modification,  for any purpose and without fee or royalty is hereby granted, provided that you include the following on ALL copies of the software and documentation or portions thereof, including modifications, that you make:

1.  The full text of this NOTICE in a location viewable to users of the redistributed or derivative work. 

2.  Any pre-existing intellectual property disclaimers, notices, or terms and conditions. If none exist, a short notice of the following form (hypertext is preferred, text is permitted) should be used within the body of any redistributed or derivative code: "Copyright © 2001 World Wide Web Consortium, (Massachusetts Institute of Technology, Institut National de Recherche en Informatique et en Automatique, Keio University). All Rights Reserved. http://www.w3.org/Consortium/Legal/" 

3.  Notice of any changes or modifications to the W3C files, including the date changes were made. (We recommend you provide URIs to the location from which the code is derived.)   

Original W3C files; http://www.w3.org/2001/06/soap-envelope
Changes made: 
     - reverted namespace to http://schemas.xmlsoap.org/soap/envelope/
     - reverted mustUnderstand to only allow 0 and 1 as lexical values
	 - made encodingStyle a global attribute 20020825
	 - removed default value from mustUnderstand attribute declaration

THIS SOFTWARE AND DOCUMENTATION IS PROVIDED "AS IS," AND COPYRIGHT HOLDERS MAKE NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO, WARRANTIES OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF THE SOFTWARE OR DOCUMENTATION WILL NOT INFRINGE ANY THIRD PARTY PATENTS, COPYRIGHTS, TRADEMARKS OR OTHER RIGHTS.

COPYRIGHT HOLDERS WILL NOT BE LIABLE FOR ANY DIRECT, INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING OUT OF ANY USE OF THE SOFTWARE OR DOCUMENTATION.

The name and trademarks of copyright holders may NOT be used in advertising or publicity pertaining to the software without specific, written prior permission. Title to copyright in this software and any associated documentation will at all times remain with copyright holders.

-->

<!-- 
   Jan 16, 2012
   
   Found most recent WSI-compliant schema mentioned in: http://www.ws-i.org/profiles/basicprofile-1.1-2004-08-24.html
   at url : http://schemas.xmlsoap.org/soap/envelope/2004-01-21.xsd 
   
   Changes made (mentioned in http://schemas.xmlsoap.org/soap/envelope/2004-01-21.xsd):
       
      same as above, but also
      
	 - added xml:lang to faultstring per WS-I BP  
	 - removed 'trailer' wildcard from Envelope per WS-I BP 
      
   
   Changes made in this file:
    - added xml:lang to faultstring per WS-I BP
    - decided not to remove 'trailer' wildcard to prevent breakage with existing user base.
   
 -->
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"
           xmlns:tns="http://schemas.xmlsoap.org/soap/envelope/"
           targetNamespace="http://schemas.xmlsoap.org/soap/envelope/" >

   <xs:import namespace="http://www.w3.org/XML/1998/namespace" schemaLocation="../../../../w3/www/xml/_1998/namespace/xml.xsd"/>
     
  <!-- Envelope, header and body -->
  <xs:element name="Envelope" type="tns:Envelope" />
  <xs:complexType name="Envelope" >
    <xs:sequence>
      <xs:element ref="tns:Header" minOccurs="0" />
      <xs:element ref="tns:Body" minOccurs="1" />
      <xs:any namespace="##other" minOccurs="0" maxOccurs="unbounded" processContents="lax" />
    </xs:sequence>
    <xs:anyAttribute namespace="##other" processContents="lax" />
  </xs:complexType>

  <xs:element name="Header" type="tns:Header" />
  <xs:complexType name="Header" >
    <xs:sequence>
      <xs:any namespace="##other" minOccurs="0" maxOccurs="unbounded" processContents="lax" />
    </xs:sequence>
    <xs:anyAttribute namespace="##other" processContents="lax" />
  </xs:complexType>
  
  <xs:element name="Body" type="tns:Body" />
  <xs:complexType name="Body" >
    <xs:sequence>
      <xs:any namespace="##any" minOccurs="0" maxOccurs="unbounded" processContents="lax" />
    </xs:sequence>
    <xs:anyAttribute namespace="##any" processContents="lax" >
	  <xs:annotation>
	    <xs:documentation>
		  Prose in the spec does not specify that attributes are allowed on the Body element
		</xs:documentation>
	  </xs:annotation>
	</xs:anyAttribute>
  </xs:complexType>

       
  <!-- Global Attributes.  The following attributes are intended to be usable via qualified attribute names on any complex type referencing them.  -->
  <xs:attribute name="mustUnderstand" >	
     <xs:simpleType>
     <xs:restriction base='xs:boolean'>
	   <xs:pattern value='0|1' />
	 </xs:restriction>
   </xs:simpleType>
  </xs:attribute>
  <xs:attribute name="actor" type="xs:anyURI" />

  <xs:simpleType name="encodingStyle" >
    <xs:annotation>
	  <xs:documentation>
	    'encodingStyle' indicates any canonicalization conventions followed in the contents of the containing element.  For example, the value 'http://schemas.xmlsoap.org/soap/encoding/' indicates the pattern described in SOAP specification
	  </xs:documentation>
	</xs:annotation>
    <xs:list itemType="xs:anyURI" />
  </xs:simpleType>

  <xs:attribute name="encodingStyle" type="tns:encodingStyle" />
  <xs:attributeGroup name="encodingStyle" >
    <xs:attribute ref="tns:encodingStyle" />
  </xs:attributeGroup>

  <xs:element name="Fault" type="tns:Fault" />
  <xs:complexType name="Fault" final="extension" >
    <xs:annotation>
	  <xs:documentation>
	    Fault reporting structure
	  </xs:documentation>
	</xs:annotation>
    <xs:sequence>
      <xs:element name="faultcode" type="xs:QName" />
      <xs:element name="faultstring" type="tns:FaultString" />
      <xs:element name="faultactor" type="xs:anyURI" minOccurs="0" />
      <xs:element name="detail" type="tns:detail" minOccurs="0" />      
    </xs:sequence>
  </xs:complexType>

<xs:complexType name="FaultString">
     <xs:simpleContent>
         <xs:extension base="xs:string">
            <xs:attribute ref="xml:lang" use="optional"/>
         </xs:extension>
     </xs:simpleContent>
</xs:complexType>

  <xs:complexType name="detail">
    <xs:sequence>
      <xs:any namespace="##any" minOccurs="0" maxOccurs="unbounded" processContents="lax" />
    </xs:sequence>
    <xs:anyAttribute namespace="##any" processContents="lax" /> 
  </xs:complexType>

</xs:schema>







```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/IBMdefined/soap.xsd`

**Size**: 5,968 characters

```xml
<?xml version="1.0" encoding="UTF-8"?><xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema">
  <xsd:group name="MIME_header_fields">
    <xsd:sequence>
      <xsd:element maxOccurs="1" minOccurs="1" name="Content-Type">
        <xsd:complexType>
          <xsd:simpleContent>
            <xsd:extension base="xsd:string">
	          <xsd:attribute name="boundary" type="xsd:string"/>
	          <xsd:attribute name="type" type="xsd:string"/>
	          <xsd:attribute name="start" type="xsd:string"/>
	          <xsd:attribute name="start-info" type="xsd:string"/>
	          <xsd:attribute name="charset" type="xsd:string"/>
	        </xsd:extension>
          </xsd:simpleContent>
        </xsd:complexType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="0" name="Content-Transfer-Encoding">
        <xsd:simpleType>
          <xsd:restriction base="xsd:string">
            <xsd:enumeration value="7bit"/>
            <xsd:enumeration value="8bit"/>
            <xsd:enumeration value="binary"/>
            <xsd:enumeration value="quoted-printable"/>
            <xsd:enumeration value="base64"/>
          </xsd:restriction>
        </xsd:simpleType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="0" name="Content-Id" type="xsd:string"/>
      <xsd:element maxOccurs="1" minOccurs="0" name="Content-Description" type="xsd:string"/>
    </xsd:sequence>
  </xsd:group>
  
    <xsd:complexType name="MIME_Headers_type">
    <xsd:sequence>
      <xsd:group ref="MIME_header_fields"/>
    </xsd:sequence>
  </xsd:complexType>

  <xsd:complexType name="Attachment_type">
    <xsd:sequence>
      <xsd:element maxOccurs="1" minOccurs="1" name="MIME_Headers" type="MIME_Headers_type"/>
      <xsd:element maxOccurs="1" minOccurs="1" name="Data" type="xsd:string"/>
    </xsd:sequence>
  </xsd:complexType>

  <xsd:complexType name="SOAP_Msg_type">
    <xsd:sequence>

      <xsd:element maxOccurs="1" minOccurs="0" name="Context">
        <xsd:complexType>
          <xsd:sequence maxOccurs="1" minOccurs="1">

            <xsd:element maxOccurs="1" minOccurs="0" name="SOAP_Version">
              <xsd:simpleType>
                <xsd:restriction base="xsd:string">
                  <xsd:enumeration value="1.1"/>
                  <xsd:enumeration value="1.2"/>
                </xsd:restriction>
              </xsd:simpleType>
            </xsd:element>

            <xsd:element maxOccurs="1" minOccurs="0" name="Namespace">
              <xsd:complexType>
                <xsd:simpleContent>
                  <xsd:extension base="xsd:string">
                     <xsd:anyAttribute namespace="##any" processContents="lax"/>
                  </xsd:extension>
                </xsd:simpleContent>
              </xsd:complexType>
            </xsd:element>
            
            <xsd:element maxOccurs="1" minOccurs="0" name="_XmlDeclaration">
              <xsd:complexType>
                <xsd:simpleContent>
                  <xsd:extension base="xsd:string">
	                <xsd:attribute name="Version" type="xsd:string"/>
	                <xsd:attribute name="Encoding" type="xsd:string"/>
	              </xsd:extension>
                </xsd:simpleContent>
              </xsd:complexType>
            </xsd:element>
            
            <xsd:element maxOccurs="1" minOccurs="0" name="XmlRoot">
              <xsd:complexType>
                <xsd:sequence maxOccurs="1" minOccurs="1">
                  <xsd:element maxOccurs="1" minOccurs="1" name="Envelope">
                     <xsd:complexType>
                        <xsd:sequence maxOccurs="1" minOccurs="0">
                           <xsd:element maxOccurs="1" minOccurs="0" name="Header" type="xsd:anyType"/>
                           <xsd:element maxOccurs="1" minOccurs="0" name="Body" type="xsd:anyType"/>
                        </xsd:sequence>
                      </xsd:complexType>
                  </xsd:element>
                </xsd:sequence>
              </xsd:complexType>
            </xsd:element>

            <xsd:element maxOccurs="1" minOccurs="0" name="MIME_Headers" type="MIME_Headers_type"/>
          </xsd:sequence>

          <xsd:attribute name="port" type="xsd:string"/>
          <xsd:attribute name="portType" type="xsd:string"/>
          <xsd:attribute name="portTypeNamespace" type="xsd:string"/>
          <xsd:attribute name="operation" type="xsd:string"/>
          <xsd:attribute name="operationType" type="xsd:string"/>
          <xsd:attribute name="service" type="xsd:string"/>
          <xsd:attribute name="serviceNamespace" type="xsd:string"/>
          <xsd:attribute name="fileName" type="xsd:string"/>         
        </xsd:complexType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="0" name="Header">
        <xsd:complexType>
          <xsd:sequence>
               <xsd:any namespace="##any" processContents="lax" minOccurs="0" maxOccurs="unbounded" />     
          </xsd:sequence>
          <xsd:anyAttribute namespace="##any" processContents="lax"/>
        </xsd:complexType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="1" name="Body">
        <xsd:complexType>
              <xsd:sequence>
              <xsd:any namespace="##any" processContents="lax" minOccurs="0"  maxOccurs="1" />     
            </xsd:sequence>
          <xsd:anyAttribute namespace="##any" processContents="lax"/>
        </xsd:complexType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="0" name="Attachment">
        <xsd:complexType>
          <xsd:sequence maxOccurs="unbounded" minOccurs="0">
            <!-- xsd:element name="your-content-ID" type="Attachment_type"/ -->
            <xsd:any namespace="##any" processContents="lax"/>	
          </xsd:sequence>
        </xsd:complexType>
      </xsd:element>
    </xsd:sequence>
  </xsd:complexType>

    <xsd:element name="SOAP_Domain_Msg" type="SOAP_Msg_type">
  </xsd:element>
</xsd:schema>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/IntegracionWSConsultaMovimientosVales.loadrule`

**Size**: 975 characters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<scm:sourceControlLoadRule xmlns:scm="http://com.ibm.team.scm" eclipseProjectOptions="create" version="1">
	<itemLoadRule alternateName="IntegracionWSConsultaMovimientosVales">
        <component name="IntegracionWSConsultaMovimientosVales"/>
        <item repositoryPath="/"/>
    </itemLoadRule>
	<itemLoadRule alternateName="GenMappingSOAP">
        <component name="GenMappingSOAP"/>
        <item repositoryPath="/"/>
    </itemLoadRule>
    <itemLoadRule alternateName="EsquemasComunes">
        <component name="EsquemasComunes"/>
        <item repositoryPath="/"/>
    </itemLoadRule>
	<itemLoadRule alternateName="Utilitarios_V2">
        <component name="Utilitarios_V2"/>
        <item repositoryPath="/"/>
    </itemLoadRule>
    <itemLoadRule alternateName="MulticanalidadUtilitarios">
        <component name="MulticanalidadUtilitarios"/>
        <item repositoryPath="/"/>
    </itemLoadRule>
</scm:sourceControlLoadRule>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/IntegracionWSConsultaMovimientosVales.wsdl`

**Size**: 3,808 characters

```xml
<?xml version="1.0" encoding="UTF-8"?><wsdl:definitions xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" name="IntegracionWSConsultaMovimientosVales" targetNamespace="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:tns="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsd1="http://www.dinersclub.com.ec/2016/DinHeader">
  <wsdl:documentation>
    <wsdl:appinfo source="WMQI_APPINFO">
      <MRWSDLAppInfo imported="true">
        <generatedXSD location="IntegracionWSConsultaMovimientosVales_InlineSchema1.xsd"/>
        <binding hasEncoding="false" imported="true" name="IntegracionWSConsultaMovimientosValesSOAP" originalBindingStyle="document"/>
      </MRWSDLAppInfo>
    </wsdl:appinfo>
  </wsdl:documentation>
  <wsdl:types>
    
            <xsd:schema>
<xsd:import namespace="http://www.dinersclub.com.ec/2016/DinHeader" schemaLocation="../EsquemasComunes/DinHeader.xsd">
    	</xsd:import>
    </xsd:schema>
        <xsd:schema targetNamespace="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:err="http://www.dinersclub.com.ec/2016/DinError" xmlns:hea="http://www.dinersclub.com.ec/2016/DinHeader" xmlns:ibmSchExtn="http://www.ibm.com/schema/extensions">

<xsd:import namespace="http://www.dinersclub.com.ec/2016/DinHeader" schemaLocation="../EsquemasComunes/DinHeader.xsd">
    	</xsd:import>
<xsd:include schemaLocation="IntegracionWSConsultaMovimientosVales_InlineSchema1.xsd"/>
    </xsd:schema>
    </wsdl:types>
  <wsdl:message name="ConsultaMovimientosValesRequest">
    <wsdl:part element="tns:ConsultaMovimientosVales" name="parameters"/>
    <wsdl:part element="xsd1:dinHeader" name="dinHeaderParameters"/>
  </wsdl:message>
  <wsdl:message name="ConsultaMovimientosValesResponse">
    <wsdl:part element="tns:ConsultaMovimientosValesResponse" name="parameters"/>
    <wsdl:part element="xsd1:dinHeader" name="dinHeaderParameters"/>
  </wsdl:message>
  <wsdl:portType name="IntegracionWSConsultaMovimientosVales">
    <wsdl:operation name="ConsultaMovimientosVales">
      <wsdl:input message="tns:ConsultaMovimientosValesRequest"/>
      <wsdl:output message="tns:ConsultaMovimientosValesResponse"/>
    </wsdl:operation>
  </wsdl:portType>
  <wsdl:binding name="IntegracionWSConsultaMovimientosValesSOAP" type="tns:IntegracionWSConsultaMovimientosVales">

  	<soap:binding style="document" transport="http://schemas.xmlsoap.org/soap/http"/>
  	<wsdl:operation name="ConsultaMovimientosVales">

  		<soap:operation soapAction="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales/ConsultaMovimientosVales"/>
  		<wsdl:input>
			<soap:header message="tns:ConsultaMovimientosValesRequest" part="dinHeaderParameters" use="literal"/>
        	<soap:body parts="parameters" use="literal"/>
  		</wsdl:input>
  		<wsdl:output>
			<soap:header message="tns:ConsultaMovimientosValesResponse" part="dinHeaderParameters" use="literal"/>
        	<soap:body parts="parameters" use="literal"/>
  		</wsdl:output>
  	</wsdl:operation>
  </wsdl:binding>
  <wsdl:service name="IntegracionWSConsultaMovimientosVales">
    <wsdl:port binding="tns:IntegracionWSConsultaMovimientosValesSOAP" name="IntegracionWSConsultaMovimientosValesSOAP">
      <soap:address location="http:/localhost:7800/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales"/>
    </wsdl:port>
  </wsdl:service>
</wsdl:definitions>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/IntegracionWSConsultaMovimientosVales_InlineSchema1.xsd`

**Size**: 13,622 characters

```xml
<?xml version="1.0" encoding="UTF-8"?><xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:err="http://www.dinersclub.com.ec/2016/DinError" xmlns:hea="http://www.dinersclub.com.ec/2016/DinHeader" xmlns:ibmSchExtn="http://www.ibm.com/schema/extensions" xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:tns="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" xmlns:xsd1="http://www.dinersclub.com.ec/2016/DinHeader">

    	<xsd:import namespace="http://www.dinersclub.com.ec/2016/DinError" schemaLocation="../EsquemasComunes/DinError.xsd"/>
    	<xsd:element ibmSchExtn:docRoot="true" name="ConsultaMovimientosVales">
    		<xsd:complexType>
    			<xsd:sequence>
    				<xsd:element maxOccurs="1" minOccurs="1" name="dinBody" type="tns:dinBodyTypeIn"/>
    			</xsd:sequence>
    		</xsd:complexType>
    	</xsd:element>
    	<xsd:element ibmSchExtn:docRoot="true" name="ConsultaMovimientosValesResponse">
    		<xsd:complexType>
    			<xsd:sequence>
    				<xsd:element maxOccurs="1" minOccurs="0" name="dinBody" type="tns:dinBodyTypeOut"/>
    				<xsd:element maxOccurs="1" minOccurs="0" name="dinError" type="err:errorTraceTip"/>
    			</xsd:sequence>
    		</xsd:complexType>
    	</xsd:element>

    	<xsd:complexType name="dinBodyTypeIn">
    		<xsd:sequence>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="rucEstablecimiento">
    				<xsd:simpleType>
    					<xsd:restriction base="xsd:string">


    						<xsd:pattern value="\d*" />
    						<xsd:whiteSpace value="collapse" />
    						<xsd:length value="13" />
    					</xsd:restriction>
    				</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="tipInformacion">
    				<xsd:simpleType>
    					<xsd:restriction base="xsd:string">

    						<xsd:length value="1" />
    						<xsd:pattern value="[L,P]" />
    						<xsd:whiteSpace value="collapse" />
    					</xsd:restriction>
    				</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="codMarca">
    				<xsd:simpleType>
    					<xsd:restriction base="xsd:string">

    						<xsd:length value="2" />

    						<xsd:pattern value="[A-Z]{2}|[0]{2}" />
    						<xsd:whiteSpace value="collapse" />
    					</xsd:restriction>
    				</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="0"
    				name="numCompPago">
    				<xsd:simpleType>
    					<xsd:restriction base="xsd:string">
    						<xsd:maxLength value="30" />
    						<xsd:pattern value="\d*" />
    						<xsd:whiteSpace value="collapse" />
    					</xsd:restriction>
    				</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="0"
    				name="listaComercios" type="tns:listaComerciosType">
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="0"
    				name="tipBusqueda">
    				<xsd:simpleType>
    					<xsd:restriction base="xsd:string">

    						<xsd:pattern value="[1,0]*" />
    						<xsd:whiteSpace value="collapse" />
    						<xsd:maxLength value="1" />
    					</xsd:restriction>
    				</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="0"
    				name="fecDesde">
    				<xsd:simpleType>
    					<xsd:restriction base="xsd:string">

    						<xsd:pattern
    							value="((19|20)[0-9][0-9](0[1-9]|1[012])(0[1-9]|[12][0-9]|3[01]))*" />
    						<xsd:whiteSpace value="collapse" />
    						<xsd:pattern
    							value="((19|20)[0-9][0-9]((0)(2))(0[1-9]|[12][0-9]))*">
    						</xsd:pattern>
    						<xsd:maxLength value="8" />
    					</xsd:restriction>
    				</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="0"
    				name="fecHasta">
    				<xsd:simpleType>
    					<xsd:restriction base="xsd:string">

    						<xsd:pattern
    							value="((19|20)[0-9][0-9](0[1-9]|1[012])(0[1-9]|[12][0-9]|3[01]))*" />
    						<xsd:whiteSpace value="collapse" />
    						<xsd:pattern
    							value="((19|20)[0-9][0-9]((0)(2))(0[1-9]|[12][0-9]))*">
    						</xsd:pattern>
    						<xsd:maxLength value="8" />
    					</xsd:restriction>
    				</xsd:simpleType>
    			</xsd:element>

    			<xsd:element name="listaMarcas" type="tns:listaMarcasType1" maxOccurs="1" minOccurs="0"></xsd:element>
    		</xsd:sequence>
    	</xsd:complexType>

    	<xsd:complexType name="listaComerciosType">
    		<xsd:sequence>
    			<xsd:element maxOccurs="unbounded" minOccurs="0" name="comercios" type="tns:comerciosType">
    			</xsd:element>
    		</xsd:sequence>
    	</xsd:complexType>

    	<xsd:complexType name="comerciosType">
    		<xsd:sequence>
    			<xsd:element maxOccurs="1" minOccurs="0" name="codEstablecimiento">
    				<xsd:simpleType>
    					<xsd:restriction base="xsd:string">
    						<xsd:maxLength value="10"/>

    						<xsd:pattern value="\d*"/>
    					</xsd:restriction>
    				</xsd:simpleType>
    			</xsd:element>
    		</xsd:sequence>
    	</xsd:complexType>
    
    	<xsd:complexType name="dinBodyTypeOut">
    		<xsd:sequence>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="estadoRecap" type="xsd:string">
    			</xsd:element>
    			<xsd:element name="totalPagadoMonto" type="xsd:string"
    				maxOccurs="1" minOccurs="0">
    			</xsd:element>
    			<xsd:element name="totalAPagarMonto" type="xsd:string"
    				maxOccurs="1" minOccurs="0">
    			</xsd:element>
    			<xsd:element name="totalRechazadosMonto"
    				type="xsd:string" maxOccurs="1" minOccurs="0">
    			</xsd:element>
    			<xsd:element name="totalCDifCorrientesMonto"
    				type="xsd:string" maxOccurs="1" minOccurs="0">
    			</xsd:element>
    			<xsd:element name="totalDepositadoMonto"
    				type="xsd:string" maxOccurs="1" minOccurs="0">
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="0"
    				name="listaMarcas" type="tns:listaMarcasType">
    			</xsd:element>

    			<xsd:element name="btnCompElec" type="xsd:boolean" maxOccurs="1" minOccurs="1"></xsd:element>
    		</xsd:sequence>
    	</xsd:complexType>
    
    	<xsd:complexType name="listaMarcasType">
    		<xsd:sequence>
    			<xsd:element maxOccurs="unbounded" minOccurs="0" name="marca" type="tns:marcaType"/>
    		</xsd:sequence>
    	</xsd:complexType>
    
    	<xsd:complexType name="marcaType">
    		<xsd:sequence>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="codMarca">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="Desmarca">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:string">
      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>

    			<xsd:element name="btnCompElec" type="xsd:string"
    				maxOccurs="1" minOccurs="0">
    			</xsd:element>
    			<xsd:element maxOccurs="unbounded" minOccurs="0"
    				name="listaCanalesVenta" type="tns:listaCanalesVentaType" />

    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totPagadoRecaps">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totPagadoVales">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totPagadoMonto" type="xsd:double" />
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totAPagarRecaps">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totAPagarVales">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totAPagarMonto" type="xsd:double" />
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totRechazadoRecaps">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>

    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totRechazadoVales">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totRechazadoMonto" type="xsd:double" />
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totCDifCorrientesRecap">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totCDifCorrientesVales">
					<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totCDifCorrientesMonto" type="xsd:double" />
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totalDepositadoRecap" type="xsd:int">
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totalDepositadoVale" type="xsd:int">
    			</xsd:element>
    			<xsd:element maxOccurs="1" minOccurs="1"
    				name="totalDepositadoMonto" type="xsd:double" />
    			<xsd:element name="notasCredito" type="xsd:string" maxOccurs="1" minOccurs="0"></xsd:element>
    			<xsd:element name="totalNotasCredito" type="xsd:string" maxOccurs="1" minOccurs="0"></xsd:element>
    		</xsd:sequence>
    	</xsd:complexType>
    
    	<xsd:complexType name="listaCanalesVentaType">
    		<xsd:sequence>
      		<xsd:element maxOccurs="1" minOccurs="1" name="nomCanalVenta">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="pagadoRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="pagadoVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="pagadoMonto" type="xsd:double"/>
      		<xsd:element maxOccurs="1" minOccurs="1" name="porPagarRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="porPagarVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="porPagarMonto" type="xsd:double"/>
      		<xsd:element maxOccurs="1" minOccurs="1" name="rechazadoRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="rechazadoVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="rechazadoMonto" type="xsd:double"/>
      		<xsd:element maxOccurs="1" minOccurs="1" name="cDifCorrientesRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="cDifCorrientesVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="cDifCorrientesMonto" type="xsd:double"/>
      		<xsd:element maxOccurs="1" minOccurs="1" name="DepositadoRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="DepositadoVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="DepositadoMonto" type="xsd:double"/>
      	</xsd:sequence>
    	</xsd:complexType>
    

    	<xsd:complexType name="listaMarcasType1">
    		<xsd:sequence>
    			<xsd:element name="marca" type="tns:marcaType1" maxOccurs="unbounded" minOccurs="0"></xsd:element>
    		</xsd:sequence>
    	</xsd:complexType>

    	<xsd:complexType name="marcaType1">
    		<xsd:sequence>
    			<xsd:element name="codmarca" type="xsd:string" maxOccurs="1" minOccurs="1"></xsd:element>
    		</xsd:sequence>
    	</xsd:complexType>
</xsd:schema>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/application.descriptor`

**Size**: 312 characters

```text
<?xml version="1.0" encoding="UTF-8" standalone="yes"?><ns2:appDescriptor xmlns="http://com.ibm.etools.mft.descriptor.base" xmlns:ns2="http://com.ibm.etools.mft.descriptor.app"><references><sharedLibraryReference><libraryName>Utilitarios_V2</libraryName></sharedLibraryReference></references></ns2:appDescriptor>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/com/diners/wsconsultamovimientovales/ConsultaMovimientosVales.subflow`

**Size**: 7,246 characters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ecore:EPackage xmi:version="2.0" xmlns:xmi="http://www.omg.org/XMI" xmlns:ComIbmCompute.msgnode="ComIbmCompute.msgnode" xmlns:ComIbmTryCatch.msgnode="ComIbmTryCatch.msgnode" xmlns:ManejoError.subflow="ManejoError.subflow" xmlns:diners_utilitarios_genericos_LlamarAs400V.subflow="diners/utilitarios/genericos/LlamarAs400V.subflow" xmlns:ecore="http://www.eclipse.org/emf/2002/Ecore" xmlns:eflow="http://www.ibm.com/wbi/2005/eflow" xmlns:utility="http://www.ibm.com/wbi/2005/eflow_utility" nsURI="com/diners/wsconsultamovimientovales/ConsultaMovimientosVales.subflow" nsPrefix="com_diners_wsconsultamovimientovales_ConsultaMovimientosVales.subflow">
  <eClassifiers xmi:type="eflow:FCMComposite" name="FCMComposite_1" useDefaults="true" udpSupport="true">
    <eSuperTypes href="http://www.ibm.com/wbi/2005/eflow#//FCMBlock"/>
    <eStructuralFeatures xmi:type="ecore:EAttribute" xmi:id="Property.NodoIseries" name="NodoIseries" defaultValueLiteral="myISeriesProd">
      <eType xmi:type="ecore:EDataType" href="http://www.eclipse.org/emf/2002/Ecore#//EString"/>
    </eStructuralFeatures>
    <eStructuralFeatures xmi:type="ecore:EAttribute" xmi:id="Property.Path" name="Path" defaultValueLiteral="/QSYS.LIB/LIBOBJ.LIB/CNAMS008.SRVPGM">
      <eType xmi:type="ecore:EDataType" href="http://www.eclipse.org/emf/2002/Ecore#//EString"/>
    </eStructuralFeatures>
    <translation xmi:type="utility:TranslatableString" key="ConsultaMovimientosVales" bundleName="com/diners/wsconsultamovimientovales/ConsultaMovimientosVales" pluginId="IntegracionWSConsultaMovimientosVales"/>
    <colorGraphic16 xmi:type="utility:GIFFileGraphic" resourceName="platform:/plugin/IntegracionWSConsultaMovimientosVales/icons/full/obj16/ConsultaMovimientosVales.gif"/>
    <colorGraphic32 xmi:type="utility:GIFFileGraphic" resourceName="platform:/plugin/IntegracionWSConsultaMovimientosVales/icons/full/obj30/ConsultaMovimientosVales.gif"/>
    <composition>
      <nodes xmi:type="eflow:FCMSource" xmi:id="InTerminal.Input" location="20,20">
        <translation xmi:type="utility:TranslatableString" key="InTerminal.Input" bundleName="com/diners/wsconsultamovimientovales/ConsultaMovimientosVales" pluginId="IntegracionWSConsultaMovimientosVales"/>
      </nodes>
      <nodes xmi:type="eflow:FCMSink" xmi:id="OutTerminal.Output" location="709,19">
        <translation xmi:type="utility:TranslatableString" key="OutTerminal.Output" bundleName="com/diners/wsconsultamovimientovales/ConsultaMovimientosVales" pluginId="IntegracionWSConsultaMovimientosVales"/>
      </nodes>
      <nodes xmi:type="ComIbmCompute.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_1" location="147,128" computeExpression="esql://routine/com.diners.wsconsultamovimientovales#ConsultaMovimientosVales_ProcesarEntrada.Main">
        <translation xmi:type="utility:ConstantString" string="ProcesarEntrada"/>
      </nodes>
      <nodes xmi:type="ComIbmCompute.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_2" location="402,129" computeExpression="esql://routine/com.diners.wsconsultamovimientovales#ConsultaMovimientosVales_ProcesarSalida.Main">
        <translation xmi:type="utility:ConstantString" string="ProcesarSalida"/>
      </nodes>
      <nodes xmi:type="ComIbmCompute.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_3" location="250,16" computeExpression="esql://routine/com.diners.wsconsultamovimientovales#ConsultaMovimientosVales_MapearError.Main">
        <translation xmi:type="utility:ConstantString" string="MapearError"/>
      </nodes>
      <nodes xmi:type="ComIbmCompute.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_4" location="568,18" computeExpression="esql://routine/com.diners.wsconsultamovimientovales#ConsultaMovimientosVales_MapearSalida.Main">
        <translation xmi:type="utility:ConstantString" string="MapearSalida"/>
      </nodes>
      <nodes xmi:type="ComIbmTryCatch.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_5" location="111,20">
        <translation xmi:type="utility:ConstantString" string="Try Catch"/>
      </nodes>
      <nodes xmi:type="ManejoError.subflow:FCMComposite_1" xmi:id="FCMComposite_1_6" location="459,18">
        <translation xmi:type="utility:ConstantString" string="ManejoError"/>
      </nodes>
      <nodes xmi:type="diners_utilitarios_genericos_LlamarAs400V.subflow:FCMComposite_1" xmi:id="FCMComposite_1_7" location="270,129">
        <translation xmi:type="utility:ConstantString" string="LlamarAs400V"/>
      </nodes>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_1" targetNode="FCMComposite_1_5" sourceNode="InTerminal.Input" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_2" targetNode="FCMComposite_1_1" sourceNode="FCMComposite_1_5" sourceTerminalName="OutTerminal.try" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_3" targetNode="FCMComposite_1_3" sourceNode="FCMComposite_1_5" sourceTerminalName="OutTerminal.catch" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_4" targetNode="FCMComposite_1_6" sourceNode="FCMComposite_1_3" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.Input"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_5" targetNode="FCMComposite_1_4" sourceNode="FCMComposite_1_6" sourceTerminalName="OutTerminal.Output" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_6" targetNode="FCMComposite_1_7" sourceNode="FCMComposite_1_1" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.Input"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_7" targetNode="FCMComposite_1_2" sourceNode="FCMComposite_1_7" sourceTerminalName="OutTerminal.Output" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_8" targetNode="FCMComposite_1_6" sourceNode="FCMComposite_1_2" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.Input"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_9" targetNode="OutTerminal.Output" sourceNode="FCMComposite_1_4" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.in"/>
    </composition>
    <propertyOrganizer>
      <propertyDescriptor groupName="Group.Basic" configurable="true" userDefined="true" describedAttribute="Property.NodoIseries">
        <propertyName xmi:type="utility:TranslatableString" key="Property.NodoIseries" bundleName="com/diners/wsconsultamovimientovales/ConsultaMovimientosVales" pluginId="IntegracionWSConsultaMovimientosVales"/>
        <propertyDescriptor groupName="Group.Basic" configurable="true" userDefined="true" describedAttribute="Property.Path">
          <propertyName xmi:type="utility:TranslatableString" key="Property.Path" bundleName="com/diners/wsconsultamovimientovales/ConsultaMovimientosVales" pluginId="IntegracionWSConsultaMovimientosVales"/>
        </propertyDescriptor>
      </propertyDescriptor>
    </propertyOrganizer>
    <stickyBoard/>
  </eClassifiers>
</ecore:EPackage>

```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/com/diners/wsconsultamovimientovales/ConsultaMovimientosVales_ProcesarEntrada.esql`

**Size**: 10,333 characters

```sql
/*
* File name:Consultar_ProcesarEntrada.esql
* Purpose:  Consultar Informacion del Tercero Autorizado
* Authors:  Javier Mejia
* Date      21 Mayo 2020
* Version:  1.0
* @copyright  Diners Club S. A. 2020.  All rights reserved.
*/
BROKER SCHEMA com.diners.wsconsultamovimientovales

DECLARE ns NAMESPACE 'https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales';

/*
*  Modulo de ConsultarProductos_ProcesarEntrada
*/
CREATE COMPUTE MODULE ConsultaMovimientosVales_ProcesarEntrada
	DECLARE NodoIseries EXTERNAL CHARACTER '';
	DECLARE Path EXTERNAL CHARACTER '';
	/* Function Main:  Consultar Productos Totales
	* Parameters:
	* IN:     N/A.
	* OUT:    N/A.
	* RETURNS: BOOLEAN verdadero simpre ya que se realiza el manejo 
	*          mediante variables de entorno
	*/
	CREATE FUNCTION Main() RETURNS BOOLEAN
	BEGIN
		DECLARE wsentradas REFERENCE TO Environment.Body.[ < ].dinBody;
		
		CREATE LASTCHILD OF Environment NAME 'FlujosAs400';
		DECLARE FlujosAs400 REFERENCE TO Environment.FlujosAs400;
		
		--Inicialización de variables para llamada al As400
		SET FlujosAs400.ServiceConfigurable = NodoIseries;
		SET FlujosAs400.moduloRPG = 'CNAMS008';
		SET FlujosAs400.Programa = 'ConE08';
		SET FlujosAs400.Library = 'LIBOBJ,DVMCOMUN';
		SET FlujosAs400.Path = Path;
		SET FlujosAs400.longitudSalida = '18609';
		
		DECLARE EntradaAs400 REFERENCE TO Environment;
		CREATE LASTCHILD OF FlujosAs400.Entrada AS EntradaAs400 NAME 'CONE08';
	
		--Se mapea campos de entrada para el programa CONE08
		SET EntradaAs400.RUCESTABLECIMI = wsentradas.rucEstablecimiento;
		SET EntradaAs400.TIPINFORMACION = wsentradas.tipInformacion;
		SET EntradaAs400.CODMARCA = wsentradas.codMarca;
		SET EntradaAs400.NUMCOMPPAGO = wsentradas.numCompPago;
		SET EntradaAs400.TIPBUSQUEDA = wsentradas.tipBusqueda;
		SET EntradaAs400.FECDESDE = wsentradas.fecDesde;
		SET EntradaAs400.FECHASTA = wsentradas.fecHasta;
		
		DECLARE lstComercions REFERENCE TO wsentradas.listaComercios;
		DECLARE auxCom INTEGER 1;
		
		--Se recorre la lista de entrada
		WHILE auxCom <= 350 DO
			DECLARE listaComercios REFERENCE TO EntradaAs400;
			CREATE LASTCHILD OF EntradaAs400 AS listaComercios NAME 'LISTACOMERCIOS';
			
			IF lstComercions.[auxCom].codEstablecimiento <> '' THEN
				SET listaComercios.CODESTABLECIMI = lstComercions.[auxCom].codEstablecimiento;
			ELSE
				SET listaComercios.CODESTABLECIMI = '';
			END IF;
			
			SET auxCom = auxCom + 1;
		END WHILE; 
		
		DECLARE lstMarca REFERENCE TO wsentradas.listaMarcas;
		DECLARE auxMar INTEGER 1;
		
		--Se recorre la lista de entrada
		WHILE auxMar <= 10 DO
			DECLARE listaMarca REFERENCE TO EntradaAs400;
			CREATE LASTCHILD OF EntradaAs400 AS listaMarca NAME 'LISTAMARCASIN';
			
			IF lstMarca.[auxMar].codmarca <> '' THEN
				SET listaMarca.CODMARCA = lstMarca.[auxMar].codmarca;
			ELSE
				SET listaMarca.CODMARCA = '';
			END IF;
			
			SET auxMar = auxMar + 1;
		END WHILE; 
		
		RETURN TRUE;
	END;
END MODULE;

/*
*  Modulo de ConsultarProductos_ProcesarRespuesta
*/
CREATE COMPUTE MODULE ConsultaMovimientosVales_ProcesarSalida
	/* Function Main:  Consultar Productos Totales
	* Parameters:
	* IN:     N/A.
	* OUT:    N/A.
	* RETURNS: BOOLEAN verdadero simpre ya que se realiza el manejo 
	*          mediante variables de entorno
	*/
	CREATE FUNCTION Main() RETURNS BOOLEAN
	BEGIN
		--Se inicializa el patro de decimales
		DECLARE responseWSAs400 REFERENCE TO Environment.FlujosAs400.Salida;
		--Se crea environment de respuesta
		CREATE LASTCHILD OF Environment NAME 'Response';
		DECLARE datosSalida REFERENCE TO Environment.Response;
		
		IF FIELDTYPE(responseWSAs400.MessageOut) IS NULL THEN
			DECLARE responseAs400 REFERENCE TO responseWSAs400.CONE08OUT;
			SET datosSalida.estadoRecap = responseAs400.ESTREC;
			
			SET datosSalida.totalPagadoMonto = CAST(responseAs400.TOTALPAGADO AS DECIMAL) / 1;
			SET datosSalida.totalAPagarMonto = CAST(responseAs400.TOTALAPAGAR AS DECIMAL) / 1;
			SET datosSalida.totalRechazadosMonto = CAST(responseAs400.TOTALRECHAZA AS DECIMAL) / 1;
			SET datosSalida.totalCDifCorrientesMonto = CAST(responseAs400.TOTALCDIFCOR AS DECIMAL) / 1;
			SET datosSalida.totalDepositadoMonto = CAST(responseAs400.TOTALDEPOSI AS DECIMAL) / 1;
			
			DECLARE listaMarca REFERENCE TO datosSalida;
			CREATE LASTCHILD OF datosSalida AS listaMarca NAME 'listaMarcas';
			
			DECLARE listaMarcas REFERENCE TO responseAs400.LISMARCAS;
			
			--Se recorre la lista de salida
			WHILE LASTMOVE(listaMarcas) DO
				IF listaMarcas.CODMARCAO <> '' THEN
					DECLARE datosMarca REFERENCE TO listaMarca;
					CREATE LASTCHILD OF listaMarca AS datosMarca NAME 'marca';
					
					SET datosMarca.codMarca = listaMarcas.CODMARCAO;
					SET datosMarca.Desmarca = listaMarcas.DESMARCA;
					SET datosMarca.btnCompElec = listaMarcas.FCVIR;
					
					IF listaMarcas.FCVIR = 'S' THEN
						SET datosMarca.btnCompElec = 'true';
					ELSE
						SET datosMarca.btnCompElec = 'false';
					END IF;
					
					--Se recorre la lista interna
					DECLARE listaCanales REFERENCE TO listaMarcas.LISTCANALVEDS;
					WHILE LASTMOVE(listaCanales) DO
						IF listaCanales.NOMCANALVENTA <> '' THEN
							/*DECLARE lstCanales REFERENCE TO datosCanales;
							CREATE LASTCHILD OF datosCanales AS lstCanales NAME 'listaCanales';*/
							DECLARE lstCanales REFERENCE TO datosMarca;
							CREATE LASTCHILD OF datosMarca AS lstCanales NAME 'listaCanalesVenta';
							
							SET lstCanales.nomCanalVenta = listaCanales.NOMCANALVENTA;
							SET lstCanales.pagadoRecaps = CAST(listaCanales.PAGADORECAPS AS INT) / 1;
							SET lstCanales.pagadoVales = CAST(listaCanales.PAGADOVALES AS INT) / 1;
							SET lstCanales.pagadoMonto = CAST(listaCanales.PAGADOMONTO AS DECIMAL) / 1;
							SET lstCanales.porPagarRecaps = CAST(listaCanales.PORPAGARRECAP AS INT) / 1;
							SET lstCanales.porPagarVales = CAST(listaCanales.PORPAGARVALES AS INT) / 1;
							SET lstCanales.porPagarMonto = CAST(listaCanales.PORPAGARMONTO AS DECIMAL) / 1;
							SET lstCanales.rechazadoRecaps = CAST(listaCanales.RECHAZADORECA AS INT) / 1;
							SET lstCanales.rechazadoVales = CAST(listaCanales.RECHAZADOVALE AS INT) / 1;
							--Se cambia el valor por decimales
							SET lstCanales.rechazadoMonto = CAST(listaCanales.RECHAZADOMONT AS DECIMAL) / 1;
							SET lstCanales.cDifCorrientesRecaps = CAST(listaCanales.CDIFCORRIEREC AS INT) / 1;
							SET lstCanales.cDifCorrientesVales = CAST(listaCanales.CDIFCORRIEVAL AS INT) / 1;
							SET lstCanales.cDifCorrientesMonto = CAST(listaCanales.CDIFCORRIEMON AS DECIMAL) / 1;
							SET lstCanales.DepositadoRecaps = CAST(listaCanales.DEPOSITADOREC AS INT) / 1;
							SET lstCanales.DepositadoVales = CAST(listaCanales.DEPOSITADOVAL AS INT) / 1;
							SET lstCanales.DepositadoMonto = CAST(listaCanales.DEPOSITADOMON AS DECIMAL) / 1;
						END IF;
						
						MOVE listaCanales NEXTSIBLING;
					END WHILE;
					
					--Se mapea los siguientes campos
					SET datosMarca.totPagadoRecaps = CAST(listaMarcas.TOTPAGADORECAP AS INT) / 1;
					SET datosMarca.totPagadoVales = CAST(listaMarcas.TOTPAGADOVALES AS INT) / 1;
					SET datosMarca.totPagadoMonto = CAST(listaMarcas.TOTPAGADOMONTO AS DECIMAL) / 1;
					SET datosMarca.totAPagarRecaps = CAST(listaMarcas.TOTAPAGARRECAP AS INT) / 1;
					SET datosMarca.totAPagarVales = CAST(listaMarcas.TOTAPAGARVALES AS INT) / 1;
					SET datosMarca.totAPagarMonto = CAST(listaMarcas.TOTAPAGARMONTO AS DECIMAL) / 1;
					SET datosMarca.totRechazadoRecaps = CAST(listaMarcas.TOTRECHAZARECA AS INT) / 1;
					SET datosMarca.totRechazadoVales = CAST(listaMarcas.TOTRECHAZAVALE AS INT) / 1;
					SET datosMarca.totRechazadoMonto = CAST(listaMarcas.TOTRECHAZAMONT AS DECIMAL) / 1;
					SET datosMarca.totCDifCorrientesRecap = CAST(listaMarcas.TOTCDIFCORRREC AS INT) / 1;
					SET datosMarca.totCDifCorrientesVales = CAST(listaMarcas.TOTCDIFCORRVAL AS INT) / 1;
					SET datosMarca.totCDifCorrientesMonto = CAST(listaMarcas.TOTCDIFCORRMOT AS DECIMAL) / 1;
					SET datosMarca.totalDepositadoRecap = CAST(listaMarcas.TOTDEPOSITREC AS INT) / 1;
					SET datosMarca.totalDepositadoVale = CAST(listaMarcas.TOTDEPOSITVAL AS INT) / 1;
					--Se cambia el valor por decimales
					SET datosMarca.totalDepositadoMonto = CAST(listaMarcas.TOTDEPOSITMON AS DECIMAL) / 1;
					SET datosMarca.notasCredito = listaMarcas.NUMNOTASDEBIT;
					SET datosMarca.totalNotasCredito = CAST(listaMarcas.TOTNOTASDEBIT AS DECIMAL) / 1;
				END IF;
					
				MOVE listaMarcas NEXTSIBLING;
			END WHILE;
		END IF;
		
		RETURN TRUE;
	END;
END MODULE;


/*
*  Modulo de ConsultarProductos_MapearSalida
*/
CREATE COMPUTE MODULE ConsultaMovimientosVales_MapearSalida
	/* Function Main:  Consultar Productos Totales
	* Parameters:
	* IN:     N/A.
	* OUT:    N/A.
	* RETURNS: BOOLEAN verdadero simpre ya que se realiza el manejo 
	*          mediante variables de entorno
	*/
	CREATE FUNCTION Main() RETURNS BOOLEAN
	BEGIN
		--Se mapea la respuesta
		DECLARE headerCall REFERENCE TO Environment.Header;
		CALL diners.header.comun.MappingHeader(headerCall, 1);
		
		DECLARE tagHeader REFERENCE TO OutputRoot.SOAP;
		CREATE LASTCHILD OF OutputRoot.SOAP AS tagHeader NAME 'Header'; 
		SET tagHeader = headerCall;
		
		DECLARE tagBody REFERENCE TO OutputRoot.SOAP;
		CREATE LASTCHILD OF OutputRoot.SOAP AS tagBody NAME 'Body';
		
		SET tagBody.ns:ConsultaMovimientosValesResponse.dinBody = Environment.Response;
		SET tagBody.ns:ConsultaMovimientosValesResponse.dinError = Environment.error;
				
		RETURN TRUE;
	END;
END MODULE;


/*
*  Modulo de ConsultarProductos_MapearError
*/
CREATE COMPUTE MODULE ConsultaMovimientosVales_MapearError
	/* Function Main:  Consultar Productos Totales
	* Parameters:
	* IN:     N/A.
	* OUT:    N/A.
	* RETURNS: BOOLEAN verdadero simpre ya que se realiza el manejo 
	*          mediante variables de entorno
	*/
	CREATE FUNCTION Main() RETURNS BOOLEAN
	BEGIN
		DECLARE headerCall REFERENCE TO Environment.Header;
		CALL diners.header.comun.MappingHeader(headerCall, 1);
		
		DECLARE tagHeader REFERENCE TO OutputRoot.SOAP;
		CREATE LASTCHILD OF OutputRoot.SOAP AS tagHeader NAME 'Header'; 
		SET tagHeader = headerCall;
		
		--Se mapea el error
		IF Environment.validarError <> 1 THEN
			SET Environment.validarError = 3;
		END IF;
		
		RETURN TRUE;
	END;
END MODULE;

```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/com/diners/wsconsultamovimientovales/GeneracionErrores.subflow`

**Size**: 3,598 characters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ecore:EPackage xmi:version="2.0" xmlns:xmi="http://www.omg.org/XMI" xmlns:ComIbmCompute.msgnode="ComIbmCompute.msgnode" xmlns:ManejoError.subflow="ManejoError.subflow" xmlns:ecore="http://www.eclipse.org/emf/2002/Ecore" xmlns:eflow="http://www.ibm.com/wbi/2005/eflow" xmlns:utility="http://www.ibm.com/wbi/2005/eflow_utility" nsURI="com/diners/wsconsultamovimientovales/GeneracionErrores.subflow" nsPrefix="com_diners_wsconsultamovimientovales_GeneracionErrores.subflow">
  <eClassifiers xmi:type="eflow:FCMComposite" name="FCMComposite_1" useDefaults="true" udpSupport="true">
    <eSuperTypes href="http://www.ibm.com/wbi/2005/eflow#//FCMBlock"/>
    <translation xmi:type="utility:TranslatableString" key="GeneracionErrores" bundleName="com/diners/wsconsultamovimientovales/GeneracionErrores" pluginId="IntegracionWSConsultaMovimientosVales"/>
    <colorGraphic16 xmi:type="utility:GIFFileGraphic" resourceName="platform:/plugin/IntegracionWSConsultaMovimientosVales/icons/full/obj16/GeneracionErrores.gif"/>
    <colorGraphic32 xmi:type="utility:GIFFileGraphic" resourceName="platform:/plugin/IntegracionWSConsultaMovimientosVales/icons/full/obj30/GeneracionErrores.gif"/>
    <composition>
      <nodes xmi:type="eflow:FCMSource" xmi:id="InTerminal.Input" location="20,20">
        <translation xmi:type="utility:TranslatableString" key="InTerminal.Input" bundleName="com/diners/wsconsultamovimientovales/GeneracionErrores" pluginId="IntegracionWSConsultaMovimientosVales"/>
      </nodes>
      <nodes xmi:type="eflow:FCMSink" xmi:id="OutTerminal.Output" location="459,22">
        <translation xmi:type="utility:TranslatableString" key="OutTerminal.Output" bundleName="com/diners/wsconsultamovimientovales/GeneracionErrores" pluginId="IntegracionWSConsultaMovimientosVales"/>
      </nodes>
      <nodes xmi:type="ComIbmCompute.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_1" location="106,20" computeExpression="esql://routine/com.diners.wsconsultamovimientovales#GeneracionErrores_IdentificarError.Main">
        <translation xmi:type="utility:ConstantString" string="IdentificarError"/>
      </nodes>
      <nodes xmi:type="ComIbmCompute.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_2" location="337,21" computeExpression="esql://routine/com.diners.wsconsultamovimientovales#GeneracionErrores_MapeoError.Main">
        <translation xmi:type="utility:ConstantString" string="MapeoError"/>
      </nodes>
      <nodes xmi:type="ManejoError.subflow:FCMComposite_1" xmi:id="FCMComposite_1_3" location="224,21">
        <translation xmi:type="utility:ConstantString" string="ManejoError"/>
      </nodes>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_1" targetNode="FCMComposite_1_1" sourceNode="InTerminal.Input" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_2" targetNode="FCMComposite_1_3" sourceNode="FCMComposite_1_1" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.Input"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_3" targetNode="FCMComposite_1_2" sourceNode="FCMComposite_1_3" sourceTerminalName="OutTerminal.Output" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_4" targetNode="OutTerminal.Output" sourceNode="FCMComposite_1_2" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.in"/>
    </composition>
    <propertyOrganizer/>
    <stickyBoard/>
  </eClassifiers>
</ecore:EPackage>

```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/com/diners/wsconsultamovimientovales/GeneracionErrores_IdentificarError.esql`

**Size**: 1,009 characters

```sql
BROKER SCHEMA com.diners.wsconsultamovimientovales


CREATE COMPUTE MODULE GeneracionErrores_IdentificarError
	CREATE FUNCTION Main() RETURNS BOOLEAN
	BEGIN
		SET Environment.operacion = InputLocalEnvironment.Destination.RouterList.DestinationData.labelName;
		SET Environment.validarError = 2;
		SET Environment.codigo = 'IIB-001';
		SET Environment.fecha = CURRENT_TIMESTAMP;
		SET Environment.tipoError = 'T' ;

		RETURN TRUE;
	END;
END MODULE;


CREATE COMPUTE MODULE GeneracionErrores_MapeoError
	CREATE FUNCTION Main() RETURNS BOOLEAN
	BEGIN
		DECLARE headerCall REFERENCE TO InputRoot.SOAP.Header;
		CALL diners.header.comun.MappingHeaderFailureGeneral(headerCall.SOAP,0);
		SET OutputRoot.SOAP.Header = headerCall;
		
		DECLARE strTemp CHARACTER;
		DECLARE operacion CHARACTER;
		
		SET operacion = REPLACE(Environment.operacion, 'Response', '');
		SET strTemp = 'SET OutputRoot.SOAP.Body.ns:'||operacion||'Response.dinError = Environment.error;';
		EVAL(strTemp);
		
		RETURN TRUE;
	END;
END MODULE;

```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosVales/com/diners/wsconsultamovimientovales/WSConsultaMovimientosVales.msgflow`

**Size**: 6,150 characters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<ecore:EPackage xmi:version="2.0" xmlns:xmi="http://www.omg.org/XMI" xmlns:ComIbmCompute.msgnode="ComIbmCompute.msgnode" xmlns:ComIbmLabel.msgnode="ComIbmLabel.msgnode" xmlns:ComIbmRouteToLabel.msgnode="ComIbmRouteToLabel.msgnode" xmlns:ComIbmSOAPInput.msgnode="ComIbmSOAPInput.msgnode" xmlns:ComIbmSOAPReply.msgnode="ComIbmSOAPReply.msgnode" xmlns:com_diners_wsconsultamovimientovales_ConsultaMovimientosVales.subflow="com/diners/wsconsultamovimientovales/ConsultaMovimientosVales.subflow" xmlns:com_diners_wsconsultamovimientovales_GeneracionErrores.subflow="com/diners/wsconsultamovimientovales/GeneracionErrores.subflow"
    xmlns:ecore="http://www.eclipse.org/emf/2002/Ecore" xmlns:eflow="http://www.ibm.com/wbi/2005/eflow" xmlns:utility="http://www.ibm.com/wbi/2005/eflow_utility" nsURI="com/diners/wsconsultamovimientovales/WSConsultaMovimientosVales.msgflow" nsPrefix="com_diners_wsconsultamovimientovales_WSConsultaMovimientosVales.msgflow">
  <eClassifiers xmi:type="eflow:FCMComposite" name="FCMComposite_1">
    <eSuperTypes href="http://www.ibm.com/wbi/2005/eflow#//FCMBlock"/>
    <translation xmi:type="utility:TranslatableString" key="WSConsultaMovimientosVales" bundleName="com/diners/wsconsultamovimientovales/WSConsultaMovimientosVales" pluginId="IntegracionWSConsultaMovimientosVales"/>
    <colorGraphic16 xmi:type="utility:GIFFileGraphic" resourceName="platform:/plugin/IntegracionWSConsultaMovimientosVales/icons/full/obj16/WSConsultaMovimientosVales.gif"/>
    <colorGraphic32 xmi:type="utility:GIFFileGraphic" resourceName="platform:/plugin/IntegracionWSConsultaMovimientosVales/icons/full/obj30/WSConsultaMovimientosVales.gif"/>
    <composition>
      <nodes xmi:type="ComIbmSOAPReply.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_2" location="622,72">
        <translation xmi:type="utility:ConstantString" string="SOAP Reply"/>
      </nodes>
      <nodes xmi:type="ComIbmRouteToLabel.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_3" location="282,112">
        <translation xmi:type="utility:ConstantString" string="Route To Label"/>
      </nodes>
      <nodes xmi:type="ComIbmLabel.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_4" location="118,254" labelName="ConsultaMovimientosVales">
        <translation xmi:type="utility:ConstantString" string="et_ConsultaMovimientosVales"/>
      </nodes>
      <nodes xmi:type="ComIbmCompute.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_5" location="173,111" computeExpression="esql://routine/diners.logs#IniciarConfLogs.Main">
        <translation xmi:type="utility:ConstantString" string="IniciarLogs"/>
      </nodes>
      <nodes xmi:type="ComIbmCompute.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_6" location="516,152" computeExpression="esql://routine/diners.logs#FinalizarConfLogs.Main">
        <translation xmi:type="utility:ConstantString" string="FinalizarLogs"/>
      </nodes>
      <nodes xmi:type="com_diners_wsconsultamovimientovales_GeneracionErrores.subflow:FCMComposite_1" xmi:id="FCMComposite_1_9" location="422,24">
        <translation xmi:type="utility:ConstantString" string="GeneracionErrores"/>
      </nodes>
      <nodes xmi:type="ComIbmSOAPInput.msgnode:FCMComposite_1" xmi:id="FCMComposite_1_1" location="64,45" wsdlFileName="IntegracionWSConsultaMovimientosVales.wsdl" selectedPortType="IntegracionWSConsultaMovimientosVales" selectedBinding="IntegracionWSConsultaMovimientosValesSOAP" selectedPort="IntegracionWSConsultaMovimientosValesSOAP" targetNamespace="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" useHTTPTransport="true"
          urlSelector="/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" allowQueryWSDL="true">
        <translation xmi:type="utility:ConstantString" string="SOAP Input"/>
        <mustUnderstandHeadersWSDLDefined header="ConsultaMovimientosValesRequest" namespace="http://www.dinersclub.com.ec/2016/DinHeader" operationName="ConsultaMovimientosVales"/>
      </nodes>
      <nodes xmi:type="com_diners_wsconsultamovimientovales_ConsultaMovimientosVales.subflow:FCMComposite_1" xmi:id="FCMComposite_1_7" location="390,249">
        <translation xmi:type="utility:ConstantString" string="ConsultaMovimientosVales"/>
      </nodes>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_3" targetNode="FCMComposite_1_3" sourceNode="FCMComposite_1_5" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_6" targetNode="FCMComposite_1_2" sourceNode="FCMComposite_1_6" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_8" targetNode="FCMComposite_1_2" sourceNode="FCMComposite_1_9" sourceTerminalName="OutTerminal.Output" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_1" targetNode="FCMComposite_1_5" sourceNode="FCMComposite_1_1" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.in"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_2" targetNode="FCMComposite_1_9" sourceNode="FCMComposite_1_1" sourceTerminalName="OutTerminal.failure" targetTerminalName="InTerminal.Input"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_4" targetNode="FCMComposite_1_9" sourceNode="FCMComposite_1_1" sourceTerminalName="OutTerminal.catch" targetTerminalName="InTerminal.Input"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_5" targetNode="FCMComposite_1_7" sourceNode="FCMComposite_1_4" sourceTerminalName="OutTerminal.out" targetTerminalName="InTerminal.Input"/>
      <connections xmi:type="eflow:FCMConnection" xmi:id="FCMConnection_7" targetNode="FCMComposite_1_6" sourceNode="FCMComposite_1_7" sourceTerminalName="OutTerminal.Output" targetTerminalName="InTerminal.in"/>
    </composition>
    <propertyOrganizer/>
    <stickyBoard/>
  </eClassifiers>
</ecore:EPackage>

```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosValeslib/IBMdefined/org/w3/www/xml/_1998/namespace/xml.xsd`

**Size**: 2,890 characters

```xml
<?xml version='1.0'?>
<!-- DOCTYPE has been removed from this copy -->
<xs:schema targetNamespace="http://www.w3.org/XML/1998/namespace" xmlns:xs="http://www.w3.org/2001/XMLSchema" xml:lang="en">

 <xs:annotation>
  <xs:documentation>
   See http://www.w3.org/XML/1998/namespace.html and
   http://www.w3.org/TR/REC-xml for information about this namespace.
  </xs:documentation>
 </xs:annotation>

 <xs:annotation>
  <xs:documentation>This schema defines attributes and an attribute group
        suitable for use by
        schemas wishing to allow xml:base, xml:lang or xml:space attributes
        on elements they define.

        To enable this, such a schema must import this schema
        for the XML namespace, e.g. as follows:
        &lt;schema . . .>
         . . .
         &lt;import namespace="http://www.w3.org/XML/1998/namespace"
                    schemaLocation="http://www.w3.org/2001/03/xml.xsd"/>

        Subsequently, qualified reference to any of the attributes
        or the group defined below will have the desired effect, e.g.

        &lt;type . . .>
         . . .
         &lt;attributeGroup ref="xml:specialAttrs"/>
 
         will define a type which will schema-validate an instance
         element with any of those attributes</xs:documentation>
 </xs:annotation>

 <xs:annotation>
  <xs:documentation>In keeping with the XML Schema WG's standard versioning
   policy, this schema document will persist at
   http://www.w3.org/2001/03/xml.xsd.
   At the date of issue it can also be found at
   http://www.w3.org/2001/xml.xsd.
   The schema document at that URI may however change in the future,
   in order to remain compatible with the latest version of XML Schema
   itself.  In other words, if the XML Schema namespace changes, the version
   of this document at
   http://www.w3.org/2001/xml.xsd will change
   accordingly; the version at
   http://www.w3.org/2001/03/xml.xsd will not change.
  </xs:documentation>
 </xs:annotation>

 <xs:attribute name="lang" type="xs:language">
  <xs:annotation>
   <xs:documentation>In due course, we should install the relevant ISO 2- and 3-letter
         codes as the enumerated possible values . . .</xs:documentation>
  </xs:annotation>
 </xs:attribute>

 <xs:attribute name="space" default="preserve">
  <xs:simpleType>
   <xs:restriction base="xs:NCName">
    <xs:enumeration value="default"/>
    <xs:enumeration value="preserve"/>
   </xs:restriction>
  </xs:simpleType>
 </xs:attribute>

 <xs:attribute name="base" type="xs:anyURI">
  <xs:annotation>
   <xs:documentation>See http://www.w3.org/TR/xmlbase/ for
                     information about this attribute.</xs:documentation>
  </xs:annotation>
 </xs:attribute>

 <xs:attributeGroup name="specialAttrs">
  <xs:attribute ref="xml:base"/>
  <xs:attribute ref="xml:lang"/>
  <xs:attribute ref="xml:space"/>
 </xs:attributeGroup>

</xs:schema>

```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosValeslib/IBMdefined/org/xmlsoap/schemas/soap/envelope/soapenv11.xsd`

**Size**: 7,130 characters

```xml
<?xml version='1.0' encoding='UTF-8' ?>

<!-- Schema for the SOAP/1.1 envelope

Portions © 2001 DevelopMentor. 
© 2001 W3C (Massachusetts Institute of Technology, Institut National de Recherche en Informatique et en Automatique, Keio University). All Rights Reserved.  
 
This document is governed by the W3C Software License [1] as described in the FAQ [2].
[1] http://www.w3.org/Consortium/Legal/copyright-software-19980720
[2] http://www.w3.org/Consortium/Legal/IPR-FAQ-20000620.html#DTD 
By obtaining, using and/or copying this work, you (the licensee) agree that you have read, understood, and will comply with the following terms and conditions:

Permission to use, copy, modify, and distribute this software and its documentation, with or without modification,  for any purpose and without fee or royalty is hereby granted, provided that you include the following on ALL copies of the software and documentation or portions thereof, including modifications, that you make:

1.  The full text of this NOTICE in a location viewable to users of the redistributed or derivative work. 

2.  Any pre-existing intellectual property disclaimers, notices, or terms and conditions. If none exist, a short notice of the following form (hypertext is preferred, text is permitted) should be used within the body of any redistributed or derivative code: "Copyright © 2001 World Wide Web Consortium, (Massachusetts Institute of Technology, Institut National de Recherche en Informatique et en Automatique, Keio University). All Rights Reserved. http://www.w3.org/Consortium/Legal/" 

3.  Notice of any changes or modifications to the W3C files, including the date changes were made. (We recommend you provide URIs to the location from which the code is derived.)   

Original W3C files; http://www.w3.org/2001/06/soap-envelope
Changes made: 
     - reverted namespace to http://schemas.xmlsoap.org/soap/envelope/
     - reverted mustUnderstand to only allow 0 and 1 as lexical values
	 - made encodingStyle a global attribute 20020825
	 - removed default value from mustUnderstand attribute declaration

THIS SOFTWARE AND DOCUMENTATION IS PROVIDED "AS IS," AND COPYRIGHT HOLDERS MAKE NO REPRESENTATIONS OR WARRANTIES, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO, WARRANTIES OF MERCHANTABILITY OR FITNESS FOR ANY PARTICULAR PURPOSE OR THAT THE USE OF THE SOFTWARE OR DOCUMENTATION WILL NOT INFRINGE ANY THIRD PARTY PATENTS, COPYRIGHTS, TRADEMARKS OR OTHER RIGHTS.

COPYRIGHT HOLDERS WILL NOT BE LIABLE FOR ANY DIRECT, INDIRECT, SPECIAL OR CONSEQUENTIAL DAMAGES ARISING OUT OF ANY USE OF THE SOFTWARE OR DOCUMENTATION.

The name and trademarks of copyright holders may NOT be used in advertising or publicity pertaining to the software without specific, written prior permission. Title to copyright in this software and any associated documentation will at all times remain with copyright holders.

-->

<!-- 
   Jan 16, 2012
   
   Found most recent WSI-compliant schema mentioned in: http://www.ws-i.org/profiles/basicprofile-1.1-2004-08-24.html
   at url : http://schemas.xmlsoap.org/soap/envelope/2004-01-21.xsd 
   
   Changes made (mentioned in http://schemas.xmlsoap.org/soap/envelope/2004-01-21.xsd):
       
      same as above, but also
      
	 - added xml:lang to faultstring per WS-I BP  
	 - removed 'trailer' wildcard from Envelope per WS-I BP 
      
   
   Changes made in this file:
    - added xml:lang to faultstring per WS-I BP
    - decided not to remove 'trailer' wildcard to prevent breakage with existing user base.
   
 -->
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"
           xmlns:tns="http://schemas.xmlsoap.org/soap/envelope/"
           targetNamespace="http://schemas.xmlsoap.org/soap/envelope/" >

   <xs:import namespace="http://www.w3.org/XML/1998/namespace" schemaLocation="../../../../w3/www/xml/_1998/namespace/xml.xsd"/>
     
  <!-- Envelope, header and body -->
  <xs:element name="Envelope" type="tns:Envelope" />
  <xs:complexType name="Envelope" >
    <xs:sequence>
      <xs:element ref="tns:Header" minOccurs="0" />
      <xs:element ref="tns:Body" minOccurs="1" />
      <xs:any namespace="##other" minOccurs="0" maxOccurs="unbounded" processContents="lax" />
    </xs:sequence>
    <xs:anyAttribute namespace="##other" processContents="lax" />
  </xs:complexType>

  <xs:element name="Header" type="tns:Header" />
  <xs:complexType name="Header" >
    <xs:sequence>
      <xs:any namespace="##other" minOccurs="0" maxOccurs="unbounded" processContents="lax" />
    </xs:sequence>
    <xs:anyAttribute namespace="##other" processContents="lax" />
  </xs:complexType>
  
  <xs:element name="Body" type="tns:Body" />
  <xs:complexType name="Body" >
    <xs:sequence>
      <xs:any namespace="##any" minOccurs="0" maxOccurs="unbounded" processContents="lax" />
    </xs:sequence>
    <xs:anyAttribute namespace="##any" processContents="lax" >
	  <xs:annotation>
	    <xs:documentation>
		  Prose in the spec does not specify that attributes are allowed on the Body element
		</xs:documentation>
	  </xs:annotation>
	</xs:anyAttribute>
  </xs:complexType>

       
  <!-- Global Attributes.  The following attributes are intended to be usable via qualified attribute names on any complex type referencing them.  -->
  <xs:attribute name="mustUnderstand" >	
     <xs:simpleType>
     <xs:restriction base='xs:boolean'>
	   <xs:pattern value='0|1' />
	 </xs:restriction>
   </xs:simpleType>
  </xs:attribute>
  <xs:attribute name="actor" type="xs:anyURI" />

  <xs:simpleType name="encodingStyle" >
    <xs:annotation>
	  <xs:documentation>
	    'encodingStyle' indicates any canonicalization conventions followed in the contents of the containing element.  For example, the value 'http://schemas.xmlsoap.org/soap/encoding/' indicates the pattern described in SOAP specification
	  </xs:documentation>
	</xs:annotation>
    <xs:list itemType="xs:anyURI" />
  </xs:simpleType>

  <xs:attribute name="encodingStyle" type="tns:encodingStyle" />
  <xs:attributeGroup name="encodingStyle" >
    <xs:attribute ref="tns:encodingStyle" />
  </xs:attributeGroup>

  <xs:element name="Fault" type="tns:Fault" />
  <xs:complexType name="Fault" final="extension" >
    <xs:annotation>
	  <xs:documentation>
	    Fault reporting structure
	  </xs:documentation>
	</xs:annotation>
    <xs:sequence>
      <xs:element name="faultcode" type="xs:QName" />
      <xs:element name="faultstring" type="tns:FaultString" />
      <xs:element name="faultactor" type="xs:anyURI" minOccurs="0" />
      <xs:element name="detail" type="tns:detail" minOccurs="0" />      
    </xs:sequence>
  </xs:complexType>

<xs:complexType name="FaultString">
     <xs:simpleContent>
         <xs:extension base="xs:string">
            <xs:attribute ref="xml:lang" use="optional"/>
         </xs:extension>
     </xs:simpleContent>
</xs:complexType>

  <xs:complexType name="detail">
    <xs:sequence>
      <xs:any namespace="##any" minOccurs="0" maxOccurs="unbounded" processContents="lax" />
    </xs:sequence>
    <xs:anyAttribute namespace="##any" processContents="lax" /> 
  </xs:complexType>

</xs:schema>







```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosValeslib/IBMdefined/soap.xsd`

**Size**: 5,968 characters

```xml
<?xml version="1.0" encoding="UTF-8"?><xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema">
  <xsd:group name="MIME_header_fields">
    <xsd:sequence>
      <xsd:element maxOccurs="1" minOccurs="1" name="Content-Type">
        <xsd:complexType>
          <xsd:simpleContent>
            <xsd:extension base="xsd:string">
	          <xsd:attribute name="boundary" type="xsd:string"/>
	          <xsd:attribute name="type" type="xsd:string"/>
	          <xsd:attribute name="start" type="xsd:string"/>
	          <xsd:attribute name="start-info" type="xsd:string"/>
	          <xsd:attribute name="charset" type="xsd:string"/>
	        </xsd:extension>
          </xsd:simpleContent>
        </xsd:complexType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="0" name="Content-Transfer-Encoding">
        <xsd:simpleType>
          <xsd:restriction base="xsd:string">
            <xsd:enumeration value="7bit"/>
            <xsd:enumeration value="8bit"/>
            <xsd:enumeration value="binary"/>
            <xsd:enumeration value="quoted-printable"/>
            <xsd:enumeration value="base64"/>
          </xsd:restriction>
        </xsd:simpleType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="0" name="Content-Id" type="xsd:string"/>
      <xsd:element maxOccurs="1" minOccurs="0" name="Content-Description" type="xsd:string"/>
    </xsd:sequence>
  </xsd:group>
  
    <xsd:complexType name="MIME_Headers_type">
    <xsd:sequence>
      <xsd:group ref="MIME_header_fields"/>
    </xsd:sequence>
  </xsd:complexType>

  <xsd:complexType name="Attachment_type">
    <xsd:sequence>
      <xsd:element maxOccurs="1" minOccurs="1" name="MIME_Headers" type="MIME_Headers_type"/>
      <xsd:element maxOccurs="1" minOccurs="1" name="Data" type="xsd:string"/>
    </xsd:sequence>
  </xsd:complexType>

  <xsd:complexType name="SOAP_Msg_type">
    <xsd:sequence>

      <xsd:element maxOccurs="1" minOccurs="0" name="Context">
        <xsd:complexType>
          <xsd:sequence maxOccurs="1" minOccurs="1">

            <xsd:element maxOccurs="1" minOccurs="0" name="SOAP_Version">
              <xsd:simpleType>
                <xsd:restriction base="xsd:string">
                  <xsd:enumeration value="1.1"/>
                  <xsd:enumeration value="1.2"/>
                </xsd:restriction>
              </xsd:simpleType>
            </xsd:element>

            <xsd:element maxOccurs="1" minOccurs="0" name="Namespace">
              <xsd:complexType>
                <xsd:simpleContent>
                  <xsd:extension base="xsd:string">
                     <xsd:anyAttribute namespace="##any" processContents="lax"/>
                  </xsd:extension>
                </xsd:simpleContent>
              </xsd:complexType>
            </xsd:element>
            
            <xsd:element maxOccurs="1" minOccurs="0" name="_XmlDeclaration">
              <xsd:complexType>
                <xsd:simpleContent>
                  <xsd:extension base="xsd:string">
	                <xsd:attribute name="Version" type="xsd:string"/>
	                <xsd:attribute name="Encoding" type="xsd:string"/>
	              </xsd:extension>
                </xsd:simpleContent>
              </xsd:complexType>
            </xsd:element>
            
            <xsd:element maxOccurs="1" minOccurs="0" name="XmlRoot">
              <xsd:complexType>
                <xsd:sequence maxOccurs="1" minOccurs="1">
                  <xsd:element maxOccurs="1" minOccurs="1" name="Envelope">
                     <xsd:complexType>
                        <xsd:sequence maxOccurs="1" minOccurs="0">
                           <xsd:element maxOccurs="1" minOccurs="0" name="Header" type="xsd:anyType"/>
                           <xsd:element maxOccurs="1" minOccurs="0" name="Body" type="xsd:anyType"/>
                        </xsd:sequence>
                      </xsd:complexType>
                  </xsd:element>
                </xsd:sequence>
              </xsd:complexType>
            </xsd:element>

            <xsd:element maxOccurs="1" minOccurs="0" name="MIME_Headers" type="MIME_Headers_type"/>
          </xsd:sequence>

          <xsd:attribute name="port" type="xsd:string"/>
          <xsd:attribute name="portType" type="xsd:string"/>
          <xsd:attribute name="portTypeNamespace" type="xsd:string"/>
          <xsd:attribute name="operation" type="xsd:string"/>
          <xsd:attribute name="operationType" type="xsd:string"/>
          <xsd:attribute name="service" type="xsd:string"/>
          <xsd:attribute name="serviceNamespace" type="xsd:string"/>
          <xsd:attribute name="fileName" type="xsd:string"/>         
        </xsd:complexType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="0" name="Header">
        <xsd:complexType>
          <xsd:sequence>
               <xsd:any namespace="##any" processContents="lax" minOccurs="0" maxOccurs="unbounded" />     
          </xsd:sequence>
          <xsd:anyAttribute namespace="##any" processContents="lax"/>
        </xsd:complexType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="1" name="Body">
        <xsd:complexType>
              <xsd:sequence>
              <xsd:any namespace="##any" processContents="lax" minOccurs="0"  maxOccurs="1" />     
            </xsd:sequence>
          <xsd:anyAttribute namespace="##any" processContents="lax"/>
        </xsd:complexType>
      </xsd:element>

      <xsd:element maxOccurs="1" minOccurs="0" name="Attachment">
        <xsd:complexType>
          <xsd:sequence maxOccurs="unbounded" minOccurs="0">
            <!-- xsd:element name="your-content-ID" type="Attachment_type"/ -->
            <xsd:any namespace="##any" processContents="lax"/>	
          </xsd:sequence>
        </xsd:complexType>
      </xsd:element>
    </xsd:sequence>
  </xsd:complexType>

    <xsd:element name="SOAP_Domain_Msg" type="SOAP_Msg_type">
  </xsd:element>
</xsd:schema>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosValeslib/IntegracionWSConsolidadoVales.wsdl`

**Size**: 3,510 characters

```xml
<?xml version="1.0" encoding="UTF-8"?><wsdl:definitions xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/" name="IntegracionWSConsolidadoVales" targetNamespace="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:DC="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:xsd="http://www.w3.org/2001/XMLSchema" xmlns:xsd1="http://www.dinersclub.com.ec/2016/DinHeader">
  <wsdl:documentation>
    <wsdl:appinfo source="WMQI_APPINFO">
      <MRWSDLAppInfo imported="true">
        <binding hasEncoding="false" imported="true" name="IntegracionWSConsolidadoValesSOAP" originalBindingStyle="document"/>
      </MRWSDLAppInfo>
    </wsdl:appinfo>
  </wsdl:documentation>
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  
  <wsdl:types>
    <xsd:schema targetNamespace="http://www.dinersclub.com.ec/IntegracionWSConsolidadoVales/">
<xsd:import namespace="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" schemaLocation="IntegracionWSConsolidadoVales_InlineSchema1.xsd"/>
</xsd:schema>
    <xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema">
    	<xsd:import
    		namespace="http://www.dinersclub.com.ec/2016/DinHeader"
    		schemaLocation="../GenMulticanalidad/DinHeader.xsd">
    	</xsd:import></xsd:schema></wsdl:types>
  <wsdl:message name="ConsultaMovimientosValesRequest">
    <wsdl:part element="DC:ConsultaMovimientosVales" name="parameters"/>
    <wsdl:part element="xsd1:dinHeader" name="dinHeaderParameters"/>
  </wsdl:message>
  <wsdl:message name="ConsultaMovimientosValesResponse">
    <wsdl:part element="DC:ConsultaMovimientosValesResponse" name="parameters"/>
    <wsdl:part element="xsd1:dinHeader" name="dinHeaderParameters"/>
  </wsdl:message>
  <wsdl:portType name="IntegracionWSConsolidadoVales">
    <wsdl:operation name="ConsultaMovimientosVales">
      <wsdl:input message="DC:ConsultaMovimientosValesRequest"/>
      <wsdl:output message="DC:ConsultaMovimientosValesResponse"/>
    </wsdl:operation>
  </wsdl:portType>
  <wsdl:binding name="IntegracionWSConsolidadoValesSOAP"
  	type="DC:IntegracionWSConsolidadoVales">

  	<soap:binding style="document"
  		transport="http://schemas.xmlsoap.org/soap/http" />
  	<wsdl:operation name="ConsultaMovimientosVales">





  		<soap:operation
  			soapAction="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales/ConsultaMovimientosVales" />
  		<wsdl:input>
			<soap:header message="DC:ConsultaMovimientosValesRequest" part="dinHeaderParameters" use="literal"/>
        	<soap:body parts="parameters" use="literal"/>
  		</wsdl:input>
  		<wsdl:output>
			<soap:header message="DC:ConsultaMovimientosValesResponse" part="dinHeaderParameters" use="literal"/>
        	<soap:body parts="parameters" use="literal"/>
  		</wsdl:output>




  	</wsdl:operation>
  </wsdl:binding>
  <wsdl:service name="IntegracionWSConsolidadoVales">
    <wsdl:port binding="DC:IntegracionWSConsolidadoValesSOAP" name="IntegracionWSConsolidadoValesSOAP">
      <soap:address location="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales"/>
    </wsdl:port>
  </wsdl:service>
</wsdl:definitions>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosValeslib/IntegracionWSConsolidadoVales.xsd`

**Size**: 682 characters

```xml
<?xml version="1.0" encoding="UTF-8"?><xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:DC="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales">
  <xsd:include schemaLocation="IntegracionWSConsolidadoVales_InlineSchema1.xsd"/>

<!-- BEGIN Global group petaining to all wsdl:message definitions -->
<!-- END Global group -->


<!-- BEGIN Message Definitions for the wsdl:operations  -->
<!-- END Message Definitions -->


</xsd:schema>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosValeslib/IntegracionWSConsolidadoVales_InlineSchema1.xsd`

**Size**: 13,697 characters

```xml
<?xml version="1.0" encoding="UTF-8"?><xsd:schema xmlns:xsd="http://www.w3.org/2001/XMLSchema" targetNamespace="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:DC="https://www.dinersclub.com.ec/iib/soa/esb/GestionComercios/consultas/ConsolidadoEstablecimiento/IntegracionWSConsultaMovimientosVales" xmlns:Q1="http://www.dinersclub.com.ec/2016/DinHeader" xmlns:Q2="http://www.dinersclub.com.ec/2016/DinError" xmlns:ibmSchExtn="http://www.ibm.com/schema/extensions" xmlns:soap="http://schemas.xmlsoap.org/wsdl/soap/" xmlns:wsdl="http://schemas.xmlsoap.org/wsdl/">
                
          
          
          
          
    <xsd:import namespace="http://www.dinersclub.com.ec/2016/DinError" schemaLocation="../GenMulticanalidad/DinError.xsd"/>
    <xsd:import namespace="http://www.dinersclub.com.ec/2016/DinHeader" schemaLocation="../GenMulticanalidad/DinHeader.xsd"/>
    <xsd:element ibmSchExtn:docRoot="true" name="ConsultaMovimientosVales">
        <xsd:complexType>
          <xsd:sequence>
          	
          	<xsd:element maxOccurs="1" minOccurs="1" name="dinBody" type="DC:bodyInType"/>
          </xsd:sequence>
        </xsd:complexType>
      </xsd:element>
            <xsd:element ibmSchExtn:docRoot="true" name="ConsultaMovimientosValesResponse">
        <xsd:complexType>
          <xsd:sequence>

          	<xsd:element name="dinBody" type="DC:bodyOutType" maxOccurs="1" minOccurs="0"/>
          	<xsd:element maxOccurs="1" minOccurs="0" name="dinError" type="Q2:errorTraceTip"/>
          </xsd:sequence>
        </xsd:complexType>
      </xsd:element>
      <xsd:element ibmSchExtn:docRoot="true" name="dinHeader" type="Q1:DinHeaderTip"/>
            <xsd:complexType name="bodyInType">
      	<xsd:sequence>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="rucEstablecimiento">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">


      					<xsd:pattern value="\d*" />
      					<xsd:whiteSpace value="collapse"></xsd:whiteSpace>
      					<xsd:length value="13"></xsd:length>
      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="tipInformacion">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      					<xsd:length value="1" />
      					<xsd:pattern value="[L,P]" />
      					<xsd:whiteSpace value="collapse"></xsd:whiteSpace>
      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="codMarca">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      					<xsd:length value="2" />

      					<xsd:pattern value="[A-Z]{2}|[0]{2}" />
      					<xsd:whiteSpace value="collapse"></xsd:whiteSpace>
      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="0"
      			name="numCompPago">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">
      					<xsd:maxLength value="30" />
      					<xsd:pattern value="\d*" />
      					<xsd:whiteSpace value="collapse"></xsd:whiteSpace>
      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="0"
      			name="listaComercios" type="DC:comerciosType" />
      		<xsd:element maxOccurs="1" minOccurs="0"
      			name="tipBusqueda">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      					<xsd:pattern value="[1,0]*" />
      					<xsd:whiteSpace value="collapse"></xsd:whiteSpace>
      					<xsd:maxLength value="1"></xsd:maxLength>
      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="0"
      			name="fecDesde">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      					<xsd:pattern
      						value="((19|20)[0-9][0-9](0[1-9]|1[012])(0[1-9]|[12][0-9]|3[01]))*" />
      					<xsd:whiteSpace value="collapse"></xsd:whiteSpace>
      					<xsd:pattern
      						value="((19|20)[0-9][0-9]((0)(2))(0[1-9]|[12][0-9]))*">
      					</xsd:pattern>
      					<xsd:maxLength value="8"></xsd:maxLength>
      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="0"
      			name="fecHasta">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      					<xsd:pattern
      						value="((19|20)[0-9][0-9](0[1-9]|1[012])(0[1-9]|[12][0-9]|3[01]))*" />
      					<xsd:whiteSpace value="collapse"></xsd:whiteSpace>
      					<xsd:pattern
      						value="((19|20)[0-9][0-9]((0)(2))(0[1-9]|[12][0-9]))*">
      					</xsd:pattern>
      					<xsd:maxLength value="8"></xsd:maxLength>
      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>

      	</xsd:sequence>
            </xsd:complexType>
            <xsd:complexType name="listaComerciosType">
      	<xsd:sequence>
      		<xsd:element maxOccurs="unbounded" minOccurs="0" name="objCodEst" type="DC:CodigoEstablecimiento">

      		</xsd:element>
      	</xsd:sequence>
      </xsd:complexType>
            <xsd:complexType name="bodyOutType">
      	<xsd:sequence>
      		<xsd:element name="estadoRecap" type="xsd:string"
      			maxOccurs="1" minOccurs="1">
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="0"
      			name="listaMarcas" type="DC:marcaType" />

      		<xsd:element name="btnCompElec" type="xsd:boolean" maxOccurs="1" minOccurs="1"></xsd:element>
      	</xsd:sequence>
            </xsd:complexType>
      <xsd:complexType name="listaMarcasType1">
            	<xsd:sequence>
            		<xsd:element maxOccurs="unbounded" minOccurs="1" name="objListaMarca" type="DC:listaMarcasType"/>
            	</xsd:sequence>
            </xsd:complexType>
             <xsd:complexType name="listaMarcasType">
      	<xsd:sequence>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="codMarca">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="Desmarca">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>

      		<xsd:element maxOccurs="unbounded" minOccurs="0"
      			name="listaCanalesVenta" type="DC:listaCanalesVentaType" />
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totPagadoRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totPagadoVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totPagadoMonto" type="xsd:double" />
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totAPagarRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totAPagarVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totAPagarMonto" type="xsd:double" />
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totRechazadoRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>

      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totRechazadoVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totRechazadoMonto" type="xsd:double" />
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totCDifCorrientesRecap">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totCDifCorrientesVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1"
      			name="totCDifCorrientesMonto" type="xsd:double" />
      		<xsd:element name="totalDepositadoRecap"
      			type="xsd:int" maxOccurs="1" minOccurs="1">
      		</xsd:element>
      		<xsd:element name="totalDepositadoVale"
      			type="xsd:int" maxOccurs="1" minOccurs="1">
      		</xsd:element>
      		<xsd:element name="totalDepositadoMonto" type="xsd:double" maxOccurs="1" minOccurs="1"></xsd:element>
      	</xsd:sequence>
             </xsd:complexType>
              <xsd:complexType name="listaCanalesVentaType1">
            	<xsd:sequence>
            		<xsd:element maxOccurs="unbounded" minOccurs="1" name="objListaCanal" type="DC:listaCanalesVentaType"/>
            	</xsd:sequence>
            </xsd:complexType>
             <xsd:complexType name="listaCanalesVentaType">
      	<xsd:sequence>
      		<xsd:element maxOccurs="1" minOccurs="1" name="nomCanalVenta">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:string">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="pagadoRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="pagadoVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="pagadoMonto" type="xsd:double"/>
      		<xsd:element maxOccurs="1" minOccurs="1" name="porPagarRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="porPagarVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="porPagarMonto" type="xsd:double"/>
      		<xsd:element maxOccurs="1" minOccurs="1" name="rechazadoRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="rechazadoVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="rechazadoMonto" type="xsd:double"/>
      		<xsd:element maxOccurs="1" minOccurs="1" name="cDifCorrientesRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="cDifCorrientesVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="cDifCorrientesMonto" type="xsd:double"/>
      		<xsd:element maxOccurs="1" minOccurs="1" name="DepositadoRecaps">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="DepositadoVales">
      			<xsd:simpleType>
      				<xsd:restriction base="xsd:int">

      				</xsd:restriction>
      			</xsd:simpleType>
      		</xsd:element>
      		<xsd:element maxOccurs="1" minOccurs="1" name="DepositadoMonto" type="xsd:double"/>
      	</xsd:sequence>
      </xsd:complexType>
            
          
           
        
            <xsd:complexType name="CodigoEstablecimiento">
            	<xsd:sequence>
            		<xsd:element maxOccurs="1" minOccurs="0" name="codEstablecimiento">
            			<xsd:simpleType>
            				<xsd:restriction base="xsd:string">
            					<xsd:maxLength value="10"/>

            					<xsd:pattern value="\d*"/>
            				</xsd:restriction>
            			</xsd:simpleType>
            		</xsd:element>
            	</xsd:sequence>
            </xsd:complexType>

            <xsd:complexType name="marcaType">
            	<xsd:sequence>
            		<xsd:element name="marca" type="DC:listaMarcasType" minOccurs="0" maxOccurs="unbounded"></xsd:element>
            	</xsd:sequence>
            </xsd:complexType>

            <xsd:complexType name="comerciosType">
            	<xsd:sequence>
            		<xsd:element name="comercios" type="DC:CodigoEstablecimiento" maxOccurs="unbounded" minOccurs="0"></xsd:element>
            	</xsd:sequence>
            </xsd:complexType>
</xsd:schema>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosValeslib/IntegracionWSConsultaMovimientosValeslib.loadrule`

**Size**: 668 characters

```xml
<?xml version="1.0" encoding="UTF-8"?>
<scm:sourceControlLoadRule xmlns:scm="http://com.ibm.team.scm" eclipseProjectOptions="create" version="1">
	<itemLoadRule alternateName="IntegracionWSConsultaMovimientosValeslib">
        <component name="IntegracionWSConsultaMovimientosValeslib"/>
        <item repositoryPath="/"/>
    </itemLoadRule>
    <itemLoadRule alternateName="GenMulticanalidad">
        <component name="GenMulticanalidad"/>
        <item repositoryPath="/"/>
    </itemLoadRule>
	<itemLoadRule alternateName="CryptoProject">
        <component name="CryptoProject"/>
        <item repositoryPath="/"/>
    </itemLoadRule>
</scm:sourceControlLoadRule>
```

---

File ends here
File starts here
### 📝 `IntegracionWSConsultaMovimientosValeslib/library.descriptor`

**Size**: 375 characters

```text
<?xml version="1.0" encoding="UTF-8" standalone="yes"?><ns2:libDescriptor xmlns="http://com.ibm.etools.mft.descriptor.base" xmlns:ns2="http://com.ibm.etools.mft.descriptor.lib" type="com.ibm.etools.msgbroker.tooling.sharedLibraryNature"><references><sharedLibraryReference><libraryName>GenMulticanalidad</libraryName></sharedLibraryReference></references></ns2:libDescriptor>
```

---

File ends here