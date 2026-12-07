# AWS DevOps CI/CD Platform

An end-to-end DevOps project using AWS, Terraform,
Docker, Kubernetes, GitHub Actions and Argo CD.

## Application

Employee Management System built using Python Flask
and SQLite.

## Features

- Add employees
- View employees
- Update employee details
- Delete employees
- Health check endpoint
- Automated application tests

## Technologies

- Python
- Flask
- SQLite
- Git
- Docker
- AWS
- Terraform
- Kubernetes
- GitHub Actions
- Argo CD

## Run Locally

Install dependencies:

pip install -r requirements.txt

Start application:

python run.py

Open:

http://localhost:5000

## Health Check

http://localhost:5000/health

## Run Tests

pytest -v
