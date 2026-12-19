
# Azure Kubernetes Service (AKS) Monthly Cost Estimate

## 1. Deployment Assumptions

This estimate represents a small production-like deployment of the Churn Prediction API on Azure Kubernetes Service (AKS).

| Item | Assumption |
|---|---|
| Cloud provider | Microsoft Azure |
| Region | UAE North |
| Kubernetes service | AKS Free tier |
| Operating system | Linux |
| VM size | Standard_B2s |
| Node count | 2 worker nodes |
| Monthly hours | 730 hours |
| Application replicas | 2 minimum, 5 maximum |
| Container registry | GitHub Container Registry (GHCR) |

## 2. Estimated Monthly Costs

| Resource | Quantity / Assumption | Estimated Monthly Cost (USD) |
|---|---|---:|
| AKS worker nodes | 2 × Standard_B2s | $72.86 |
| Managed OS disks | Standard SSD, estimated allowance | $10–15 |
| Load balancing and public IP | Basic allowance | $5–10 |
| Network data transfer | Depends on outbound traffic | Variable |
| AKS Free control plane | No control-plane charge | $0 |
| GitHub Container Registry | Public package | $0 assumed |

### Estimated Monthly Total

**Approximately $88–98 USD/month**, excluding variable outbound data transfer, taxes, and optional services.

The VM estimate uses approximately $0.0499/hour per Standard_B2s Linux VM in UAE North:

2 × $0.0499 × 730 hours = $72.85/month.

The storage and networking amounts are planning allowances, not guaranteed Azure list prices. Actual charges depend on selected disk tiers, IP configuration, load-balancing rules, and traffic.

## 3. Scaling Considerations

The application uses Horizontal Pod Autoscaling (HPA):

- Minimum replicas: 2
- Maximum replicas: 5
- CPU target: 60%

HPA increases the number of application Pods but does not automatically increase the number of Azure VMs.

If a Cluster Autoscaler is configured, additional worker nodes may be provisioned when existing nodes cannot schedule pending Pods. This increases the monthly compute cost.

## 4. Cost Optimization Recommendations

1. Use the AKS Free tier for development and testing.
2. Scale down non-production workloads when they are not needed.
3. Use resource requests and limits to avoid over-provisioning.
4. Monitor CPU and memory utilization.
5. Consider Azure reservations or savings plans only for predictable long-term workloads.
6. Monitor outbound bandwidth and managed disk costs.

## 5. Limitations

This is an illustrative planning estimate, not a formal Azure quotation.

Actual prices vary by region, VM availability, subscription agreement, billing currency, disk configuration, network traffic, and usage.

The estimate assumes Linux pay-as-you-go VMs operating continuously for 730 hours per month.

## 6. References

- Azure AKS Pricing: https://azure.microsoft.com/en-us/pricing/details/kubernetes-service/
- Azure VM Pricing – UAE North: https://www.azurespeed.com/AzureVmPricing/Regions/uaenorth
- Azure Load Balancer Pricing: https://azure.microsoft.com/en-us/pricing/details/load-balancer/
- Azure AKS Cost Optimization: https://learn.microsoft.com/en-us/azure/aks/best-practices-cost
