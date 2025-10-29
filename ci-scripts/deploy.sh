#!/usr/bin/env bash
set -e
IMAGE=${1:-discoverdollar/ml-service:latest}
NAMESPACE=${NAMESPACE:-default}

echo "Setting image to $IMAGE"
kubectl -n $NAMESPACE set image deployment/finops-ml finops-ml=$IMAGE --record
kubectl -n $NAMESPACE rollout status deployment/finops-ml
