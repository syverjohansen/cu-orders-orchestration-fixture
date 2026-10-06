# Orders Orchestration

A small Airflow project for local source inspection and syntax checks.

## Project files

- `dags/orders_pipeline.py` contains the DAG definition.

The Python file can be syntax-checked without installing Airflow:

```sh
python -m compileall -q dags
```

Running the project requires an Airflow environment configured by the operator.
