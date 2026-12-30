# AI381 — MLOps Project
## Lab 5: Kubernetes Deployment, Monitoring, Autoscaling & Data Drift

**Repository:** [AI381-Lab5](https://github.com/dana10888/AI381-Lab5)  
**Branch:** `lab5`

---

## 1. Project Overview

This project demonstrates an end-to-end MLOps deployment for a customer churn prediction API.

The project integrates machine learning model serving, containerization, Kubernetes orchestration, GitOps deployment, monitoring, autoscaling, load testing, and data drift detection.

The application uses FastAPI to serve predictions through a REST API.

## 2. System Architecture

The deployment includes the following components:

| Component | Technology |
|---|---|
| API | FastAPI |
| Machine Learning | Scikit-learn |
| Model Artifacts | Joblib |
| Containerization | Docker |
| Orchestration | Kubernetes (Minikube) |
| GitOps | Argo CD |
| Gateway | Envoy Gateway |
| Autoscaling | Kubernetes HPA |
| Metrics | Prometheus |
| Dashboards | Grafana |
| Alerting | PrometheusRule / Alertmanager |
| Data Drift | Evidently |
| Load Testing | k6 |
| Model Tracking | MLflow |

### Architecture Flow

1. The client sends requests to the Churn API.
2. Envoy Gateway routes traffic to the Kubernetes Service.
3. The Service distributes requests between API Pods.
4. FastAPI loads the trained model and returns predictions.
5. Prometheus collects application and infrastructure metrics.
6. Grafana visualizes performance and system health.
7. Kubernetes HPA adjusts the number of API replicas based on CPU utilization.
8. Argo CD synchronizes Kubernetes manifests from GitHub.

## 3. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks application health |
| POST | `/predict` | Predicts customer churn |
| GET | `/metrics` | Exposes Prometheus metrics |

Example prediction request:

```bash
curl -X POST http://localhost:8000/predict \
-H "Content-Type: application/json" \
-d '{
  "tenure_months": 12,
  "monthly_charges": 70.0,
  "contract": "month-to-month",
  "internet_service": "fiber",
  "support_calls": 3
}'
```

Example response:

```json
{
  "churn_probability": 0.75,
  "model_version": "aff1a1c"
}
```

## 4. Kubernetes Deployment

The application is deployed in the `churn` namespace.

Deployment configuration:

- Initial replicas: 2
- Container port: 8000
- CPU request: 100m
- CPU limit: 500m
- Memory request: 256Mi
- Memory limit: 512Mi
- Startup, readiness, and liveness probes enabled.
- Non-root container execution.
- Restricted container security settings.

### Deploy using Argo CD

The Argo CD Application is configured to monitor:

- Repository: `dana10888/AI381-Lab5`
- Branch: `lab5`
- Path: `deploy/base`
- Namespace: `churn`

Automatic synchronization, pruning, and self-healing are enabled.

### Verify deployment

```bash
kubectl get application ai381-lab5 -n argocd

kubectl get deployment churn-api -n churn

kubectl get pods -n churn

kubectl get svc -n churn
```

## 5. Horizontal Pod Autoscaling (HPA)

The Kubernetes Horizontal Pod Autoscaler automatically adjusts the number of replicas according to CPU utilization.

Configuration:

| Setting | Value |
|---|---:|
| Minimum replicas | 2 |
| Maximum replicas | 6 |
| CPU target | 60% |

Verify HPA:

```bash
kubectl get hpa -n churn

kubectl describe hpa churn-api -n churn
```

The HPA was tested under different traffic levels and successfully scaled the deployment from 2 replicas up to 6 replicas.

## 6. Monitoring with Prometheus and Grafana

Prometheus collects application metrics using a Kubernetes ServiceMonitor.

The Churn API ServiceMonitor successfully discovered both API Pods.

The Grafana dashboard includes six panels:

1. Requests per second.
2. p95 request latency.
3. HTTP 5xx error rate.
4. Prediction distribution.
5. LLM tokens per second.
6. LLM p95 request latency.

### Prometheus access

```bash
kubectl port-forward -n monitoring \
svc/monitoring-kube-prometheus-prometheus 9090:9090
```

Open:

http://localhost:9090

### Grafana access

```bash
kubectl port-forward -n monitoring \
svc/monitoring-grafana 3000:80
```

Open:

http://localhost:3000

The dashboard is available under:

**Dashboards → AI381 churn API**

## 7. SLO and Alerting

PrometheusRule resources define the Churn API monitoring alerts:

- `ChurnAPIDown`
- `ChurnAPIHighLatency`
- `ChurnAPIHighErrorRate`

The rules are loaded into Prometheus and were verified in the Rules interface.

The alerts were inactive during the final observed healthy state.

## 8. Load Testing with k6

The application was tested using k6 to evaluate API performance under concurrent traffic.

### Test 1 — Up to 10 Virtual Users

| Metric | Result |
|---|---:|
| Virtual users | 10 |
| Total requests | 580 |
| Average latency | 8.61 ms |
| p95 latency | 11.43 ms |
| Failed requests | 0% |
| Successful checks | 100% |

### Test 2 — Up to 15 Virtual Users

| Metric | Result |
|---|---:|
| Virtual users | 15 |
| Total requests | 5,928 |
| Average latency | 122.78 ms |
| p95 latency | 255.72 ms |
| Maximum latency | 489.06 ms |
| Failed requests | 0% |
| Successful checks | 100% |

Both tests passed their configured HTTP success checks.

### Run the load test

```bash
k6 run scripts/load_test.js
```

## 9. Data Drift Detection with Evidently

Evidently was used to compare the original dataset against a shifted dataset.

| Dataset | Rows |
|---|---:|
| Reference dataset | 1,200 |
| Shifted dataset | 1,500 |

The drift report was generated successfully.

Report location:

`reports/drift_report.html`

The report is included in the repository.

## 10. Cost Estimation

The project includes an AKS cost estimation in `COST.md`.

The estimate considers:

- Azure Kubernetes Service.
- Two worker nodes.
- Standard_D2s_v5 virtual machines.
- East US reference region.
- AKS Free management tier.

**Important:** The Azure cost calculation is a planning estimate. No Azure resources were actually deployed.

## 11. Lab 6 — LLM and Agent Extension

The same repository also contains the Lab 6 implementation.

It includes:

- Ollama and Qwen 2.5 3B.
- LLM Agent.
- Retrieval-Augmented Generation (RAG).
- Guardrails.
- Customer churn prediction tool integration.
- Golden dataset evaluation.
- LLM benchmarking.
- MLflow integration.

Relevant directories:

- `llm/`
- `monitoring/values-llm.yaml`
- `reports/llm_eval.json`
- `reports/llm_eval_exact.json`
- `COST_LAB6.md`

Lab 6 components are documented separately from the Lab 5 Kubernetes deployment.

## 12. Repository Structure

```text
AI381-Lab5/
│
├── .github/workflows/
├── app/
├── artifacts/
├── data/
├── deploy/
│   ├── argocd/
│   ├── base/
│   └── platform/
├── llm/
│   ├── docs/
│   ├── eval/
│   └── tests/
├── monitoring/
├── reports/
├── scripts/
├── src/
├── tests/
│
├── Dockerfile
├── COST.md
├── COST_LAB6.md
├── MODEL_SELECTION.md
├── requirements.txt
└── README.md
```

## 13. Technologies

Python, FastAPI, Scikit-learn, Docker, Kubernetes, Minikube, Argo CD, Envoy Gateway, Helm, Prometheus, Grafana, Evidently, k6, MLflow, GitHub Actions, and Ollama.

---

**Project:** AI381 — Machine Learning Operations  
**Repository:** https://github.com/dana10888/AI381-Lab5