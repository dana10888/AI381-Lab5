# Lab 5 — Azure Kubernetes Service (AKS) Cost Estimate

## 1. Deployment assumptions

This estimate models the Lab 5 Churn API deployment on Azure Kubernetes Service.

| Component | Assumption |
|---|---|
| Cloud provider | Microsoft Azure |
| Kubernetes service | AKS |
| Region | East US (reference pricing region) |
| AKS management tier | Free |
| Worker nodes | 2 |
| VM size | Standard_D2s_v5 |
| vCPU per node | 2 |
| RAM per node | 8 GiB |
| Monthly runtime | 730 hours |
| Currency | USD |

No Azure resources were actually deployed. This is a planning estimate.

## 2. Monthly compute cost

Reference Linux pay-as-you-go VM price:
$0.096 per hour per node.

Monthly cost per node:

$0.096 × 730 = $70.08

Monthly cost for two nodes:

$70.08 × 2 = $140.16

| Resource | Monthly cost |
|---|---:|
| Worker node 1 | $70.08 |
| Worker node 2 | $70.08 |
| AKS Free control plane | $0.00 |
| **Estimated compute total** | **$140.16** |

## 3. Additional costs not included

The estimate excludes:

- Managed OS and persistent disks.
- Load Balancer and public IP charges.
- Outbound network bandwidth.
- Azure Monitor and Log Analytics ingestion.
- Backups and snapshots.
- Taxes and regional price variations.

Actual monthly billing will be higher if these services are enabled.

## 4. Cost optimization

1. Use AKS Free tier for development and educational workloads.
2. Right-size worker nodes according to actual CPU and memory usage.
3. Use cluster autoscaler when appropriate to reduce unused node capacity.
4. Stop or delete non-production clusters when they are not needed.
5. Monitor resource usage and Azure spending regularly.

Note: Kubernetes HPA scales application pods, while the cluster autoscaler adjusts the number of worker nodes. They are separate mechanisms.

## 5. Cost conclusion

The estimated monthly worker-node compute cost is $140.16
for two Standard_D2s_v5 Linux nodes running continuously.

This is a reference estimate, not an Azure invoice or a complete
production deployment quote.

## 6. References

- Azure AKS pricing:
  https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/

- AKS pricing tiers:
  https://learn.microsoft.com/en-us/azure/aks/free-standard-pricing-tiers

- Azure pricing calculator:
  https://azure.microsoft.com/en-us/pricing/calculator/
