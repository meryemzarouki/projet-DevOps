# Kubernetes (k3s sur AWS)

    kubectl apply -f deployment.yaml -f service.yaml
    kubectl rollout status deployment/flask-api
    curl http://IP_MASTER:30080/health

kind.yaml sert uniquement au test local.
