# Demand Forecast Model Validation

Synthetic-data learning project built for the Wiremind AI Product Owner internship application. Validate passenger demand forecasts by route and horizon using bias, absolute error and coverage checks, separating model drift from one-off events.

## Architecture

```mermaid
flowchart LR
  A[Synthetic transport data] --> B[Validation]
  B --> C[Python analytics]
  C --> D[KPIs and alerts]
  D --> E[Product brief]
```

## Run

```bash
python3 main.py
python3 -m unittest -v
```

## Metrics and monitoring

Deterministic demo output, input validation, alert thresholds and unit tests. No real client, pricing or passenger data is used.
