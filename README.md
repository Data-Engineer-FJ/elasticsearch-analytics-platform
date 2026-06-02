# 🚀 Elasticsearch Analytics Platform

<p align="center">

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge\&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-green?style=for-the-badge\&logo=fastapi)
![Elasticsearch](https://img.shields.io/badge/Elasticsearch-Analytics-orange?style=for-the-badge\&logo=elasticsearch)
![Kibana](https://img.shields.io/badge/Kibana-Dashboards-purple?style=for-the-badge\&logo=kibana)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue?style=for-the-badge\&logo=docker)

</p>

<p align="center">

## Plataforma Analítica End-to-End para Procesamiento, Indexación y Visualización de Datos Transaccionales

Proyecto de Ingeniería de Datos diseñado para demostrar la construcción de un pipeline completo utilizando:

**Python · FastAPI · Elasticsearch · Kibana · Docker · Testing Automatizado**

</p>

---

# 📋 Tabla de Contenidos

* [Descripción General](#-descripción-general)
* [Problema de Negocio](#-problema-de-negocio)
* [Arquitectura](#-arquitectura)
* [Flujo de Datos](#-flujo-de-datos)
* [Stack Tecnológico](#-stack-tecnológico)
* [Estructura del Proyecto](#-estructura-del-proyecto)
* [KPIs Estratégicos](#-kpis-estratégicos)
* [Dashboard Ejecutivo](#-dashboard-ejecutivo)
* [Dashboards Analíticos](#-dashboards-analíticos)
* [API REST](#-api-rest)
* [Testing](#-testing)
* [Docker](#-docker)
* [Quick Start](#-quick-start)
* [Competencias Demostradas](#-competencias-demostradas)
* [Roadmap](#-roadmap)
* [Autor](#-autor)

---

# 🎯 Descripción General

El proyecto implementa una plataforma analítica completa orientada al procesamiento y visualización de información transaccional.

La solución permite:

* Generación de datos sintéticos.
* Procesamiento ETL.
* Transformación de datasets.
* Indexación en Elasticsearch.
* Exposición mediante API REST.
* Construcción de dashboards analíticos en Kibana.
* Validación mediante pruebas automatizadas.

---

# 🎯 Problema de Negocio

Las instituciones financieras generan millones de registros diariamente a través de múltiples canales digitales.

La información suele encontrarse distribuida entre diferentes sistemas dificultando:

* Identificación de clientes de alto valor.
* Seguimiento del revenue generado.
* Monitoreo de canales transaccionales.
* Análisis de tendencias.
* Toma de decisiones basada en datos.

Este proyecto centraliza la información y permite obtener insights mediante dashboards analíticos.

---
# 💼 Business Value

Esta plataforma permite:

- Centralizar información transaccional.
- Reducir tiempos de consulta mediante Elasticsearch.
- Identificar clientes de alto valor.
- Monitorear KPIs críticos en tiempo real.
- Facilitar la toma de decisiones basada en datos.

La arquitectura puede escalar fácilmente para soportar millones de registros diarios.
# 🏗 Arquitectura

## Arquitectura General

<p align="center">
<img src="docs/architecture.svg" width="900">
</p>

## Arquitectura Técnica

| Capa        | Componente    | Función                   |
| ----------- | ------------- | ------------------------- |
| Data Source | CSV Files     | Datos transaccionales     |
| Processing  | Python ETL    | Limpieza y transformación |
| Storage     | Elasticsearch | Indexación y búsqueda     |
| Analytics   | Kibana        | Visualización             |
| API         | FastAPI       | Exposición de servicios   |

---

# 🔄 Flujo de Datos

<p align="center">
<img src="docs/flow.svg" width="250">
</p>

## Pipeline

```text
customers.csv
transactions.csv
        │
        ▼
generate_synthetic_data.py
        │
        ▼
transform_data.py
        │
        ▼
processed/*.csv
        │
        ▼
load_customers.py
load_transactions.py
        │
        ▼
Elasticsearch
```

---

# 🛠 Stack Tecnológico

## Backend

* Python 3.12
* FastAPI
* Pydantic

## Data Engineering

* Pandas
* NumPy
* ETL Pipelines

## Search & Analytics

* Elasticsearch
* Kibana

## DevOps

* Docker
* Docker Compose

## Testing

* Pytest

---

# 📂 Estructura del Proyecto

```text
elasticsearch-analytics-platform/
│
├── api/
├── config/
├── dashboards/
├── data/
│   ├── raw/
│   ├── processed/
│   └── samples/
│
├── docs/
│   ├── architecture.svg
│   ├── flow.svg
│   └── images/
│
├── ingestion/
├── scripts/
├── tests/
├── utils/
│
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# 📊 KPIs Estratégicos

| KPI                 | Valor         |
| ------------------- | ------------- |
| Revenue Total       | 1,250,942,909 |
| Total Clientes      | 10,000        |
| Total Transacciones | 12,509,429    |
| Ticket Promedio     | 100,000       |

<p align="center">
<img src="docs/images/kpi-total-revenue.png" width="220">
<img src="docs/images/kpi-total-customers.png" width="220">
<img src="docs/images/kpi-total-transactions.png" width="220">
<img src="docs/images/kpi-average-amount.png" width="220">
</p>

---

# 📈 Dashboard Ejecutivo

<p align="center">
<img src="docs/images/dashboard-completo.png" width="1000">
</p>

Dashboard consolidado para monitoreo de indicadores estratégicos.

---

# 👥 Dashboards Analíticos

<table>
<tr>
<td width="50%">

### Customer Registrations

<img src="docs/images/customer-registrations.png">

**Objetivo**

Analizar la evolución temporal del registro de clientes.

</td>

<td width="50%">

### Customers by City

<img src="docs/images/customers-by-city.png">

**Objetivo**

Identificar la distribución geográfica de clientes.

</td>
</tr>

<tr>
<td width="50%">

### Top Customers by Revenue

<img src="docs/images/top-customers-revenue.png">

**Objetivo**

Identificar clientes con mayor contribución al revenue.

</td>

<td width="50%">

### Monthly Revenue Trend

<img src="docs/images/monthly-revenue-trend.png">

**Objetivo**

Analizar la evolución de ingresos en el tiempo.

</td>
</tr>

<tr>
<td width="50%">

### Transactions by Channel

<img src="docs/images/transactions-by-channel.png">

**Canales**

* APP
* WEB
* ATM
* POS

</td>

<td width="50%">

### Transactions by Status

<img src="docs/images/transactions-by-status.png">

**Estados**

* SUCCESS
* FAILED
* PENDING

</td>
</tr>
</table>

---

# 💡 Insights Obtenidos

### Clientes

* Distribución homogénea entre ciudades.
* Identificación de clientes de alto valor.

### Revenue

* Tendencia estable de crecimiento.
* Concentración de ingresos en clientes específicos.

### Operaciones

* Balance entre canales digitales.
* Monitoreo de estados transaccionales.

---
# 🌐 API REST

La plataforma expone información analítica mediante una API REST desarrollada con FastAPI.

## Arquitectura API

```text
Cliente
   │
   ▼
FastAPI
   │
   ▼
Services Layer
   │
   ▼
Elasticsearch
```

---

## Endpoints Disponibles

### Health Check

```http
GET /health
```

Respuesta:

```json
{
  "status": "healthy"
}
```

---

### KPIs Generales

```http
GET /kpis
```

Respuesta:

```json
{
  "total_customers": 10000,
  "total_transactions": 12509429,
  "total_revenue": 1250942909,
  "average_amount": 100000
}
```

---

### Clientes

```http
GET /customers
```

---

### Transacciones

```http
GET /transactions
```

---

### Documentación Swagger

Una vez iniciado FastAPI:

<img src="docs/images/swagger-api.png">

---

# 🧪 Testing

El proyecto incluye pruebas automatizadas utilizando Pytest.

## Cobertura

* Health Check
* Customers API
* Transactions API
* KPIs API

## Estructura

```text
tests/
├── conftest.py
├── test_customers.py
├── test_health.py
├── test_kpis.py
└── test_transactions.py
```

---

## Ejecutar pruebas

```bash
pytest -v
```

Salida esperada:

```text
==========================
4 passed
==========================
```

---

# 🐳 Docker

Toda la plataforma puede ejecutarse mediante Docker Compose.

## Servicios

| Servicio      | Puerto |
| ------------- | ------ |
| Elasticsearch | 9200   |
| Kibana        | 5601   |
| FastAPI       | 8000   |

---

## Levantar infraestructura

```bash
docker compose up -d
```

Verificar contenedores:

```bash
docker ps
```

---

## Detener infraestructura

```bash
docker compose down
```

---

# ⚙️ Quick Start

## 1. Clonar repositorio

```bash
git clone https://github.com/Data-Engineer-FJ/elasticsearch-analytics-platform.git

cd elasticsearch-analytics-platform
```

---

## 2. Crear entorno virtual

Linux

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

---

## 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

## 4. Iniciar Elasticsearch y Kibana

```bash
docker compose up -d
```

---

## 5. Crear índices

```bash
python ingestion/create_index.py
```

---

## 6. Cargar clientes

```bash
python ingestion/load_customers.py
```

---

## 7. Cargar transacciones

```bash
python ingestion/load_transactions.py
```

---

## 8. Ejecutar API

```bash
uvicorn api.main:app --reload
```

---

## 9. Abrir Kibana

```text
http://localhost:5601
```

---

## 10. Abrir Swagger

```text
http://localhost:8000/docs
```

---

# 📊 Calidad de Datos

Durante el proceso ETL se aplican validaciones para garantizar la consistencia de la información.

## Validaciones

* Valores nulos.
* Tipos de datos.
* Duplicados.
* Integridad de fechas.
* Campos obligatorios.
* Formatos monetarios.

---

# 🔍 Observabilidad

La plataforma permite monitorear:

* Revenue generado.
* Clientes registrados.
* Volumen transaccional.
* Distribución por ciudad.
* Distribución por canal.
* Estado de transacciones.
* Tendencias temporales.

---

# 🚀 Competencias Demostradas

Este proyecto evidencia habilidades prácticas en:

## Data Engineering

* Diseño de pipelines ETL.
* Procesamiento de datos.
* Modelado analítico.
* Calidad de datos.
* Data Validation.

## Backend

* FastAPI.
* Arquitectura REST.
* Pydantic.
* Serialización.

## Analytics

* Elasticsearch.
* Kibana.
* KPI Design.
* Dashboard Development.

## DevOps

* Docker.
* Docker Compose.
* Linux.
* Automatización.

## Testing

* Pytest.
* API Testing.
* Test Fixtures.

---

# 📈 Roadmap

## Completado

* [x] Generación de datos sintéticos
* [x] ETL Pipeline
* [x] Procesamiento de datasets
* [x] Elasticsearch
* [x] Kibana Dashboards
* [x] FastAPI
* [x] Testing
* [x] Docker

---

## Próximas mejoras

* [ ] CI/CD con GitHub Actions
* [ ] Terraform
* [ ] AWS ECS
* [ ] AWS OpenSearch
* [ ] Airflow
* [ ] Data Quality Framework
* [ ] Métricas Prometheus
* [ ] Grafana
* [ ] Kubernetes

---

# 🎓 Aprendizajes del Proyecto

Durante la construcción de esta solución se reforzaron conocimientos en:

* Diseño de arquitecturas de datos.
* Integración Elasticsearch + Kibana.
* Exposición de servicios REST.
* Modelado de dashboards analíticos.
* Procesamiento ETL.
* Automatización de pruebas.
* Contenerización de aplicaciones.

---

# 👨‍💻 Autor

## Fredy Johel Peña Álvarez

Data Engineer especializado en:

* Data Engineering
* Big Data
* ETL / ELT
* Python
* PySpark
* SQL
* Elasticsearch
* AWS

---

### GitHub

https://github.com/Data-Engineer-FJ

### LinkedIn

https://www.linkedin.com/in/fredy-johel-pe%C3%B1a-alvarez-37a16925/

---

# ⭐ Repositorio

Si este proyecto te resultó útil:

⭐ Dale una estrella al repositorio.

🤝 Conecta conmigo para compartir experiencias en Ingeniería de Datos.

---

<p align="center">

Desarrollado por Fredy Johel Peña Álvarez

Data Engineer | Big Data | Cloud | Analytics

2026

</p>
