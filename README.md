# Healthcare ETL Pipeline with Apache Airflow

A robust **end-to-end healthcare data processing pipeline** that ingests, transforms, validates, and stores data from multiple healthcare data formats — **HL7**, **FHIR**, and **DICOM** — using **Apache Airflow**.  
Designed to simulate a real-world data engineering workflow for healthcare data integration, compliance, and analytics.

---

## 🚀 Features

- **Multi-format Data Processing**
  - HL7 (.hl7) — Electronic health messages
  - FHIR (.json) — Healthcare data exchange standard
  - DICOM (.dcm) — Medical imaging format
- **Parallel ETL Workflows** using Apache Airflow
- **Data Validation** with Great Expectations
- **Data Storage** in PostgreSQL (local or AWS RDS)
- **Cloud Integration** with AWS S3 for archival
- **Extensible** — easily add new data sources and transformations

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **Apache Airflow** — Workflow orchestration
- **PostgreSQL** — Relational database
- **AWS S3 / RDS** — Cloud storage and database
- **Great Expectations** — Data quality validation
- **pydicom, hl7, fhir.resources** — Healthcare format parsing

---

## 📂 Project Structure

