# Churn API - Service Level Objective (SLO)

## 1. Objective

The Churn Prediction API targets **99% availability** over a rolling
30-day measurement window.

## 2. Service Level Indicator (SLI)

Availability is measured as:

Successful Requests / Total Requests × 100

A successful request is an HTTP request that does not return a 5xx
server error.

## 3. Error Budget

The allowed error budget is 1% over the 30-day measurement window.

## 4. Alerting

Prometheus monitors the HTTP 5xx error rate.

The `ChurnAPIHighErrorRate` alert fires when the 5xx error rate
exceeds 1% for 5 consecutive minutes.

Severity: warning

## 5. Load Testing

The service was tested using k6 with up to 15 virtual users.

Results:
- Total requests: 6,287
- Failed requests: 0%
- p95 latency: 53.73 ms
- Successful checks: 100%

A separate test with 50 virtual users showed degradation,
including increased latency and failed requests.

## 6. Notes

The 30-day availability target is the defined SLO.
The current Prometheus alert is a short-term operational alert
and does not independently calculate 30-day availability.