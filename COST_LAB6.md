# Lab 6 — LLM Benchmark and Cost

## Configuration

- Model: qwen2.5:3b
- Hardware: CPU-only laptop, no NVIDIA GPU
- Deployment: Option B — local cloud-size simulation
- Cloud-size limits: 2 vCPU, 4 GiB RAM
- Reference compute price: $0.216 per hour (Azure Container Apps, as provided in the assignment)
- Image: ghcr.io/dana10888/ai381-lab5-llm:0d8bd92
- GitHub Actions image build: successful in 4m 48s

## Benchmark results

| Environment | Concurrency | Median TTFT (s) | Worst TTFT (s) | Tokens/s | USD per 1M tokens |
|---|---:|---:|---:|---:|---:|
| Local laptop | 1 | 0.10 | 0.16 | 10.4 | N/A |
| Local laptop | 4 | 17.46 | 18.04 | 11.5 | N/A |
| Cloud-size container | 1 | 0.17 | 0.21 | 6.6 | 9.05 |
| Cloud-size container | 4 | 24.55 | 24.95 | 8.1 | 7.37 |

## Cold start

The cloud-size container took 5.669 seconds to become API-ready.
The first generation may take additional time to load the model.

## Cost formula

Cost per million tokens = hourly price / (tokens per second * 3600) * 1000000.

The costs above are estimates printed by the benchmark using measured
throughput before rounding. No Azure resources were deployed.

## Reflection

Limiting resources reduced throughput and increased waiting time,
especially at concurrency four. Higher concurrent throughput reduced
the estimated cost per million tokens, but increased latency.

A hosted API can be cheaper for intermittent workloads when its
per-token price is lower than the cost of maintaining a dedicated
server. Scale-to-zero can avoid idle compute charges, but introduces
cold-start delays.
