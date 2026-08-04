# Cloud-Native Financial Transaction Platform

## Project Overview

This project demonstrates a cloud-native financial transaction platform built using Python Flask, Docker, Kubernetes, Amazon ECR, Amazon EKS, and GitHub Actions.

The application exposes REST APIs for basic financial account and transaction operations. The application is containerized using Docker, stored in Amazon ECR, and deployed on Amazon EKS using Kubernetes.

## Architecture

```text
Developer
    ↓
GitHub
    ↓
GitHub Actions
    ↓
Docker Build
    ↓
Amazon ECR
    ↓
Amazon EKS
    ↓
Kubernetes Deployment
    ↓
Flask Financial API
    ↓
Kubernetes LoadBalancer Service
```

## Application

The project uses a Python Flask-based REST API.

### APIs

* `GET /` — Application health check
* `GET /account` — Returns sample account information
* `GET /transaction` — Returns sample transaction information

> This is a financial-domain demonstration API and not a production banking system.

## Technologies Used

* Python
* Flask
* Docker
* Kubernetes
* Amazon EKS
* Amazon ECR
* GitHub Actions
* AWS
* Kubernetes LoadBalancer Service

## AWS Components

* Amazon EKS
* Amazon ECR
* EKS Managed Node Group
* IAM
* Kubernetes LoadBalancer

## Kubernetes Deployment

The application is deployed using Kubernetes Deployment and Service manifests.

The Deployment runs multiple application replicas for improved availability, while the LoadBalancer Service exposes the application externally.

## CI/CD Pipeline

GitHub Actions automates the application deployment workflow:

1. Checkout source code
2. Build Docker image
3. Authenticate with Amazon ECR
4. Push Docker image to ECR
5. Update the Kubernetes deployment image
6. Deploy the updated application to Amazon EKS

## Docker

The Flask application is containerized using Docker.

Example:

```bash
docker build -t financial-platform .
```

## Kubernetes

Apply the Kubernetes resources:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
```

Check running pods:

```bash
kubectl get pods
```

Check service:

```bash
kubectl get svc
```

## Project Outcome

Implemented a cloud-native financial transaction API and automated its containerized deployment to Amazon EKS using GitHub Actions, Amazon ECR, Docker, and Kubernetes.

## Author

**Harshada Ghadwaje**

AWS Cloud & DevOps Enthusiast
