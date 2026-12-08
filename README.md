# Orders Orchestration

A small Airflow project for local source inspection and syntax checks.

## Project files

- `dags/orders_pipeline.py` contains the DAG definition.
- `dags/config/orders.json` holds `message`, which the DAG reads with `json.loads`
  and prints in the `transform_orders` task (`echo <message>`).

The Python file can be syntax-checked without installing Airflow:

```sh
python -m compileall -q dags
```

Running the project requires an Airflow environment configured by the operator.
