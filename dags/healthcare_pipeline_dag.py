from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import sys
import os

# Set Python path to include DAG directory
sys.path.append(os.path.dirname(__file__))

# Import ETL functions
from etl_hl7 import run_hl7_etl
from etl_fhir import run_fhir_etl
from etl_dicom import run_dicom_etl

default_args = {
    'owner': 'airflow',
    'start_date': datetime(2023, 1, 1),
    'retries': 1,
}

with DAG(
    dag_id='healthcare_pipeline_dag',
    default_args=default_args,
    schedule_interval='@once',
    catchup=False,
    description='Run HL7, FHIR, and DICOM ETL jobs in parallel',
) as dag:

    hl7_task = PythonOperator(
        task_id='etl_hl7',
        python_callable=run_hl7_etl
    )

    fhir_task = PythonOperator(
        task_id='etl_fhir',
        python_callable=run_fhir_etl
    )

    dicom_task = PythonOperator(
        task_id='etl_dicom',
        python_callable=run_dicom_etl
    )

    [hl7_task, fhir_task, dicom_task]
