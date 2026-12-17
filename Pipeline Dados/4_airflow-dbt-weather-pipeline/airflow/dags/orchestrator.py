from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount
from datetime import datetime, timedelta
import sys

sys.path.append('/opt/airflow/extract')
from insert_records import main


default_args = {
    'description': 'A DAG to orchestrate data',
    'start_date': datetime(2025, 6, 20)
}

dag = DAG(
    dag_id='weather-api-orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=5),
    catchup=False
)

with dag:
    task1 = PythonOperator(
        task_id='ingest_data_task',
        python_callable=main
    )
    
    task2 = DockerOperator(
        task_id='transform_data_task',
        image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
        command='run',
        working_dir='/usr/app',
        mounts=[
            Mount(
                source='/Users/vbluuiza/Documents/Estudos/Youtube Tutorials/How to build an automated data pipeline using Airflow, dbt, Postgres, and Superset/weather-data-project/dbt/my_project',
                target='/usr/app',
                type='bind'
            ),
            Mount(
                source='/Users/vbluuiza/Documents/Estudos/Youtube Tutorials/How to build an automated data pipeline using Airflow, dbt, Postgres, and Superset/weather-data-project/dbt/profiles.yml',
                target='/root/.dbt/profiles.yml',
                type='bind'
            )
        ],
        network_mode='weather-data-project_my-network',
        docker_url='unix://var/run/docker.sock',
        mount_tmp_dir=False,
        auto_remove='success',
        )
    task1 >> task2