# AI Operations Platform

A production-style AI infrastructure project that demonstrates how to provision, deploy, monitor, and secure AI workloads on AWS using Infrastructure as Code (Terraform), serverless services, CI/CD pipelines, and observability tooling.

Unlike traditional AI projects that focus primarily on model development, this project emphasizes the engineering required to operate AI systems reliably in production. The goal is to demonstrate the skills expected of an AI Systems Engineer or AI Infrastructure Engineer responsible for deploying, securing, monitoring, and maintaining AI workloads at scale.

---

## Project Objectives

This project aims to demonstrate the ability to:

- Provision AWS infrastructure using Terraform
- Deploy AI services using AWS Lambda and API Gateway
- Build a Retrieval-Augmented Generation (RAG) pipeline
- Store and retrieve knowledge from AWS services
- Implement secure IAM policies following least-privilege principles
- Monitor AI workloads using CloudWatch dashboards, logs, metrics, and alarms
- Automate deployments with GitHub Actions
- Document deployment architecture, operational procedures, and cost considerations

---

## Planned Architecture
``` mermaid
flowchart TD

    A[GitHub Repository]
    A --> B[GitHub Actions]

    B --> C[Terraform]

    C --> D[AWS Infrastructure]

    D --> E[API Gateway]

    E --> F[AWS Lambda AI Service]

    F --> G[Amazon S3]
    F --> H[Vector Search]
    F --> I[CloudWatch]

    I --> J[Dashboards]
    I --> K[Alarms]
```
---

## Stage 1 - Project Foundation

Created the directory structure of the project and populated them with the right files. 

ai-operations-platform/

├── .github/
│   └── workflows/
│
├── api/
│
├── docs/
│   └── architecture.md
│
├── infrastructure/
│   └── terraform/
│       ├── modules/
│       ├── providers.tf
│       ├── variables.tf
│       ├── main.tf
│       └── outputs.tf
│
├── lambda/
│
├── monitoring/
│
├── scripts/
│
├── .gitignore
└── README.md

### Key Learning Outcomes

- Understood Infrastructure as Code (IaC)
- Desired State vs Actual State
- Terraform Providers: describes how terraform talks to the cloud service
- Terraform Variables: declares the dynamic variables within the terraform ecosystem
- Terraform Outputs: exposes useful enpoints after deployment
- terraform fmt: standard formating
- terraform init: Downloads the modules declared in the providers file and downloads a version file .terraform.lock.hcl
- terraform validate: checks terrafrom code is sythetically and structurally valid(without errors)

---

## Stage 2 – AWS Infrastructure with Terraform

Implemented Infrastructure as Code using Terraform to provision AWS resources.

### Key Learning Outcomes

- Configured AWS CLI authentication using an IAM user
- Defined Terraform providers for AWS and Random
- Parameterized infrastructure with variables
- Provisioned an Amazon S3 bucket using Terraform
- Used `terraform init`, `validate`, `plan`, and `apply`
- Learned Terraform state management
- Verified deployed resources using both Terraform and the AWS CLI

---

## Stage 2b - Remote Terraform State and Infrastructure Reliability

Create backend so that Terraform workflow is safe for repeated use and future automation.

Essentially, anogther bucket is needed to store the terraform state files. It is better to do this manually, and reference
it as the backend source in the terraform code, such that terraform references that bucket and it's contents for the latest
version of the states. We could have created a seperate terraform file that creates this infrastructure which this new 
terraform file will reference as it's backend.

--- 
