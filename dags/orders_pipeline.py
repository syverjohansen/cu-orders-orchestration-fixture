from datetime import datetime

from airflow import DAG
from airflow.operators.empty import EmptyOperator


with DAG(
    dag_id="orders_pipeline",
    description="A small order processing workflow",
    schedule=None,
    start_date=datetime(2024, 1, 1),
    catchup=False,
) as orders_pipeline:
    extract_orders = EmptyOperator(task_id="extract_orders")
    transform_orders = EmptyOperator(task_id="transform_orders")
    load_orders = EmptyOperator(task_id="load_orders")

    extract_orders >> transform_orders >> load_orders
