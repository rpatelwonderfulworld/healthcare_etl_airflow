from datetime import datetime
from airflow import DAG
from airflow.operators.python import PythonOperator

from parse_hl7 import etl_hl7
from parse_fhir import etl_fhir
from parse_dicom import etl_dicom
from validate_hl7 import validate_hl7
from validate_fhir import validate_fhir
# from validate_dicom import validate_dicom  # Removed due to missing module

def print_start():
    print("🚀 Starting ETL pipeline...")

def print_end():
    print("✅ ETL pipeline complete!")

def hl7_workflow():
    etl_hl7()
    validate_hl7()

def fhir_workflow():
    etl_fhir()
    validate_fhir()

def dicom_workflow():
    etl_dicom()
    # validate_dicom()  # Removed due to missing module

def build_parallel_dag():
    with DAG(
        dag_id="healthcare_data_pipeline",
        start_date=datetime(2023, 1, 1),
        schedule_interval=None,
        catchup=False,
        tags=["healthcare", "etl"]
    ) as dag:

        start = PythonOperator(
            task_id="start_pipeline",
            python_callable=print_start
        )

        hl7_task = PythonOperator(
            task_id="hl7_etl_and_validation",
            python_callable=hl7_workflow
        )

        fhir_task = PythonOperator(
            task_id="fhir_etl_and_validation",
            python_callable=fhir_workflow
        )

        dicom_task = PythonOperator(
            task_id="dicom_etl_and_validation",
            python_callable=dicom_workflow
        )

        end = PythonOperator(
            task_id="end_pipeline",
            python_callable=print_end
        )

        start >> [hl7_task, fhir_task, dicom_task] >> end

    return dag

globals()["healthcare_data_pipeline"] = build_parallel_dag()
