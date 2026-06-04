---
tags:
  - group/infrastructure
  - containers
  - kubernetes
category: infrastructure
topics:
  - orchestration
  - containers
  - deployments
---

# Kubernetes

## Definition

Kubernetes is a container orchestration platform for scheduling workloads, exposing services, managing configuration, and reconciling desired state.

## Core objects

- Pod: smallest schedulable workload unit.
- Deployment: manages rolling updates for replicated pods.
- Service: stable network endpoint for pods.
- ConfigMap and Secret: externalized configuration.
- Ingress: HTTP routing into the cluster.

## Operational concerns

- Resource requests and limits.
- Probes for readiness and liveness.
- RBAC and namespace isolation.
- Network policies.
- Cluster upgrade strategy.
