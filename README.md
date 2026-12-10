# Employee Management System – DevOps CI/CD Automation

An end-to-end DevOps project demonstrating automated testing, Docker image building, image publishing, and Kubernetes deployment using GitHub Actions.

## Project Overview

This project deploys a Python Flask Employee Management application using a CI/CD pipeline.

Whenever code is pushed to the `main` branch, GitHub Actions automatically:

1. Checks out the source code.
2. Installs Python dependencies.
3. Runs automated application tests.
4. Builds a Docker image.
5. Pushes the image to Docker Hub.
6. Deploys the updated image to a Minikube Kubernetes cluster using a self-hosted GitHub Actions runner.

## Architecture

```mermaid
flowchart TD
    A[Developer] --> B[GitHub Repository]
    B --> C[GitHub Actions]
    C --> D[Run Python Tests]
    D --> E[Build Docker Image]
    E --> F[Push Image to Docker Hub]
    F --> G[Self-hosted GitHub Runner]
    G --> H[Minikube Kubernetes]
    H --> I[Employee App - 2 Replicas]
```

## Technologies Used

| Technology | Purpose |
|---|---|
| Linux / Ubuntu | Development environment |
| Python | Application development |
| Flask | Web framework |
| SQLite | Database |
| Git & GitHub | Source code management |
| GitHub Actions | CI/CD automation |
| Docker | Containerization |
| Docker Hub | Image registry |
| Kubernetes | Container orchestration |
| Minikube | Local Kubernetes cluster |
| Pytest | Automated testing |
| YAML | Pipeline and Kubernetes configuration |

## Application Features

- Add employee records
- View employee records
- Update employee details
- Delete employee records
- Health check endpoint
- Automated application tests

## CI/CD Pipeline

### Continuous Integration

- GitHub Actions checks out the repository.
- Python 3.12 is configured.
- Application dependencies are installed.
- Pytest executes automated tests.

### Continuous Delivery

- Docker Buildx builds the application image.
- GitHub Actions authenticates with Docker Hub using repository secrets.
- The image is pushed with `latest` and Git commit SHA tags.
- A self-hosted runner connects to the Minikube cluster.
- Kubernetes updates the Deployment to the new image.
- Kubernetes verifies the rollout.

## Docker Hub

Docker image repository:

https://hub.docker.com/r/nikhilbarde6161/employee-app

Example image:

```bash
docker pull nikhilbarde6161/employee-app:latest
```

## Kubernetes Deployment

Deployment resources:

- Deployment: `employee-app`
- Replicas: 2
- Service: `employee-service`
- Service type: NodePort
- Container port: 5000
- NodePort: 30080

Check Kubernetes resources:

```bash
kubectl get nodes
kubectl get deployments
kubectl get pods
kubectl get services
```

Check rollout:

```bash
kubectl rollout status deployment/employee-app
```

Access the application using port forwarding:

```bash
kubectl port-forward service/employee-service 8080:5000
```

Open:

http://localhost:8080

Health check:

http://localhost:8080/health

## Run Locally

Clone the repository:

```bash
git clone https://github.com/bardenikhikh37-afk/aws-devops-cicd-platform.git
cd aws-devops-cicd-platform
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python run.py
```

Open:

http://localhost:5000

## Run Automated Tests

```bash
python -m pytest -v
```

## Docker Build

```bash
docker build -t employee-app:v1 .
```

Run the container:

```bash
docker run -p 5000:5000 employee-app:v1
```

## GitHub Secrets

Configure these repository secrets under:

Settings → Secrets and variables → Actions

| Secret | Purpose |
|---|---|
| `DOCKERHUB_USERNAME` | Docker Hub username |
| `DOCKERHUB_TOKEN` | Docker Hub access token |

## Project Results

- Automated Python testing through GitHub Actions.
- Docker image successfully built and published.
- Self-hosted GitHub Actions runner connected.
- Kubernetes deployment successfully completed.
- Two application replicas running.
- Application health endpoint verified successfully.
- Automatic deployment triggered by pushing to `main`.

## Future Enhancements

- AWS EKS deployment
- Terraform infrastructure provisioning
- Argo CD GitOps implementation
- Prometheus and Grafana monitoring
- Container image vulnerability scanning

## Author

**Nikhil Barde**

GitHub: https://github.com/bardenikhikh37-afk

Project Repository:

https://github.com/bardenikhikh37-afk/aws-devops-cicd-platform
 
