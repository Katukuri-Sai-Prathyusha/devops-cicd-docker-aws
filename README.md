# End-to-End DevOps CI/CD Pipeline on AWS

## Project Overview

This project demonstrates an end-to-end DevOps CI/CD pipeline for a Dockerized Flask web application deployed on AWS EC2.

The application is containerized using Docker, the Docker image is pushed to Docker Hub, and deployment is automated using GitHub Actions. Nginx is configured as a reverse proxy so users can access the application on HTTP port 80.

## Architecture

```text
Developer Push
   ↓
GitHub Repository
   ↓
GitHub Actions Workflow
   ↓
Build Docker Image
   ↓
Push Image to Docker Hub
   ↓
SSH into AWS EC2
   ↓
Pull Latest Docker Image
   ↓
Stop Old Container
   ↓
Run New Container
   ↓
Nginx Reverse Proxy
   ↓
User Browser
```

## Application Flow

```text
User Browser
   ↓ HTTP port 80
Nginx on EC2
   ↓ forwards traffic to port 5000
Docker Container
   ↓
Flask Application
```

## Tools and Technologies Used

- AWS EC2
- Ubuntu Linux
- Docker
- Docker Hub
- GitHub
- GitHub Actions
- GitHub Secrets
- Nginx
- Python Flask
- SSH

## Features

- Dockerized Python Flask application
- Docker image pushed to Docker Hub
- Automated deployment using GitHub Actions
- Secure secrets management using GitHub Secrets
- Application deployed on AWS EC2
- Nginx configured as a reverse proxy
- Application accessible on HTTP port 80
- Health check endpoint included
- Real troubleshooting documented

## Docker Image

```text
katukurisaiprathyusha/devops-cicd-app:latest
```

## GitHub Secrets Used

The following secrets were configured in GitHub Actions:

```text
DOCKER_USERNAME
DOCKER_PASSWORD
EC2_HOST
EC2_USERNAME
EC2_SSH_KEY
```

These secrets are used to securely log in to Docker Hub and connect to the EC2 instance using SSH.

## CI/CD Deployment Process

1. Developer pushes code to the `main` branch.
2. GitHub Actions workflow starts automatically.
3. Workflow logs in to Docker Hub using GitHub Secrets.
4. Docker image is built from the Dockerfile.
5. Docker image is pushed to Docker Hub.
6. GitHub Actions connects to AWS EC2 using SSH.
7. EC2 pulls the latest Docker image from Docker Hub.
8. Existing Docker container is stopped and removed.
9. New Docker container is started on port 5000.
10. Nginx forwards public HTTP traffic from port 80 to the Docker container.
11. User accesses the updated application in the browser.

## Application Endpoints

```text
http://<EC2_PUBLIC_IP>
http://<EC2_PUBLIC_IP>/health
```

## Screenshots

### 1. GitHub Actions Workflow Success

![GitHub Actions Success](screenshots/01-github-actions-success.png)

The GitHub Actions workflow completed successfully. It built the Docker image, pushed it to Docker Hub, and deployed the application to EC2.

### 2. Docker Hub Image

![Docker Hub Image](screenshots/02-dockerhub-image.png)

The Docker image was pushed successfully to Docker Hub with the `latest` tag.

### 3. EC2 Instance Running

![EC2 Running](screenshots/03-ec2-running.png)

The AWS EC2 instance was used as the deployment server for the Dockerized Flask application.

### 4. Docker Container Running on EC2

![Docker Container Running](screenshots/04-docker-container-running.png)

The Docker container is running on EC2 and exposing the Flask application on port 5000.

### 5. Nginx Running

![Nginx Running](screenshots/05-nginx-running.png)

Nginx is running as a reverse proxy and forwarding traffic from port 80 to the Flask container on port 5000.

### 6. Final Application Output

![Final App Output](screenshots/06-final-app-output.png)

The final application is accessible through the EC2 public IP. The displayed app version confirms that the deployment was completed using GitHub Actions.

## Important Commands

### Build Docker Image

```bash
docker build -t devops-cicd-app .
```

### Run Docker Container Locally

```bash
docker run -d -p 5000:5000 --name devops-cicd-container devops-cicd-app
```

### Login to Docker Hub

```bash
docker login
```

### Tag Docker Image

```bash
docker tag devops-cicd-app:latest katukurisaiprathyusha/devops-cicd-app:latest
```

### Push Docker Image to Docker Hub

```bash
docker push katukurisaiprathyusha/devops-cicd-app:latest
```

### Pull Latest Image on EC2

```bash
sudo docker pull katukurisaiprathyusha/devops-cicd-app:latest
```

### Run Container on EC2

```bash
sudo docker run -d \
  --name devops-cicd-container \
  -p 5000:5000 \
  katukurisaiprathyusha/devops-cicd-app:latest
```

### Check Running Containers

```bash
sudo docker ps
```

### Start Existing Container

```bash
sudo docker start devops-cicd-container
```

### Restart Nginx

```bash
sudo systemctl restart nginx
```

### Check Nginx Status

```bash
sudo systemctl status nginx
```

## Nginx Reverse Proxy Configuration

Nginx was configured to forward traffic from port 80 to the Flask application running inside the Docker container on port 5000.

```nginx
server {
    listen 80;

    server_name _;

    location / {
        proxy_pass http://localhost:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## GitHub Actions Workflow Summary

The GitHub Actions workflow performs the following steps:

```text
Checkout source code
Login to Docker Hub
Build Docker image
Push Docker image to Docker Hub
Connect to EC2 using SSH
Pull latest Docker image
Stop and remove old container
Run new container
Restart Nginx
```

## Troubleshooting Faced

### 1. Docker Permission Issue

Problem:

```text
permission denied while trying to connect to the Docker daemon
```

Fix:

```text
Used sudo with Docker commands.
```

Example:

```bash
sudo docker ps
sudo docker build -t devops-cicd-app .
```

### 2. Docker Hub Push Denied

Problem:

```text
push access denied
```

Fix:

```text
Created a Docker Hub access token, logged in with the correct Docker Hub username, tagged the image correctly, and pushed the image again.
```

### 3. SSH Connection Issue

Problem:

```text
SSH was hanging while connecting to EC2.
```

Fix:

```text
Checked EC2 public IP, security group inbound rule for port 22, key file permission, and used the correct Ubuntu username.
```

Correct SSH format:

```bash
ssh -i devops-cicd-key.pem ubuntu@<EC2_PUBLIC_IP>
```

### 4. Container Stopped After EC2 Restart

Problem:

```text
Docker container was stopped after EC2 was stopped and started again.
```

Fix:

```bash
sudo docker start devops-cicd-container
sudo systemctl restart nginx
```

### 5. GitHub Actions Secrets Setup

Problem:

```text
GitHub Actions needed secure credentials to access Docker Hub and EC2.
```

Fix:

```text
Configured GitHub repository secrets for Docker Hub login, EC2 host, EC2 username, and EC2 SSH private key.
```

## Key Learnings

- Created a Dockerized Flask application
- Built and tested Docker images locally
- Pushed Docker images to Docker Hub
- Deployed Docker containers on AWS EC2
- Configured Nginx as a reverse proxy
- Created GitHub Actions CI/CD workflow
- Used GitHub Secrets for secure automation
- Automated deployment from GitHub to EC2
- Troubleshot Docker, SSH, Docker Hub, and deployment issues

## Resume Summary

Built an end-to-end DevOps CI/CD pipeline using GitHub Actions to automate deployment of a Dockerized Flask application on AWS EC2. The pipeline builds and pushes Docker images to Docker Hub, connects to EC2 using SSH, replaces the running container, and serves the application through Nginx on port 80.
