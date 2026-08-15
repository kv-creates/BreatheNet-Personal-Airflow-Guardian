# BreatheNet Personal Airflow Guardian

## Personal airflow and exposure guardian

Models room-level air exchange and recommends low-cost actions when a person may be exposed to stale air.

```mermaid
flowchart LR
I[Field observations] --> E[Local decision engine] --> O[Prioritized output] --> H[Expert review]
```

## Run

```bash
python -m pip install -r requirements.txt
python run.py
```

The demo creates `artifacts/airflow_plan.csv`. All included data is synthetic. This is a research prototype, not a certified medical, safety, disaster-response, environmental, or public-health system. Validate with domain experts before deployment.

## License

MIT
