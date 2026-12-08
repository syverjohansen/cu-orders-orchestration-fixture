import json
from datetime import datetime
from pathlib import Path

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator

CONFIG = json.loads((Path(__file__).parent / "config" / "orders.json").read_text())

with DAG(
    dag_id="orders_pipeline",
    description="A small order processing workflow",
    schedule=None,
    start_date=datetime(2024, 1, 1),
    catchup=False,
) as orders_pipeline:
    extract_orders = EmptyOperator(task_id="extract_orders")
    transform_orders = BashOperator(
        task_id="transform_orders", bash_command=f"echo {CONFIG['message']}"
    )
    load_orders = EmptyOperator(task_id="load_orders")

    extract_orders >> transform_orders >> load_orders
