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

## Technology Stack

| Category | Technologies |
|-----------|--------------|
| Cloud | AWS |
| Infrastructure | Terraform |
| Compute | AWS Lambda |
| API | API Gateway |
| AI | Amazon Bedrock (Nova Micro) |
| Language | Python |
| Storage | Amazon S3 |
| Monitoring | CloudWatch (planned) |
| CI/CD | GitHub Actions (planned) |
| Version Control | Git |

---

## Architecture

```mermaid
flowchart TD

    Developer --> GitHub

    GitHub --> Terraform

    Terraform --> S3State["Terraform State (S3 Backend)"]

    Terraform --> APIGateway["Amazon API Gateway"]

    Terraform --> Lambda["AWS Lambda"]

    Lambda --> Bedrock["Amazon Bedrock (Nova Micro)"]

    Lambda --> CloudWatch["CloudWatch Logs"]

    APIGateway --> Client["REST Client / Frontend"]

    Client --> APIGateway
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
## Stage 2b – Remote Terraform State and Infrastructure Reliability

Configured a remote Terraform backend using Amazon S3 to store infrastructure state safely outside the local machine.

### Key Learning Outcomes

- Remote Terraform state
- Infrastructure collaboration
- State versioning
- Infrastructure recovery
- Separation between managed infrastructure and Terraform backend
--- 

## Stage 3 – Serverless AI API

Built the first production-style serverless AI endpoint using AWS Lambda, API Gateway, and Amazon Bedrock.

### What was implemented

- Created a Python Lambda handler
- Packaged Lambda deployment artifacts
- Automated Lambda deployment through Terraform
- Created an HTTP API using API Gateway
- Connected API Gateway to Lambda using Lambda Proxy Integration
- Configured IAM execution roles and permissions
- Implemented request validation and structured JSON responses
- Successfully exposed a `/chat` REST endpoint

### Key Learning Outcomes

- Packaging Lambda deployment artifacts
- API Gateway HTTP APIs
- Lambda Proxy Integration
- IAM execution roles
- Terraform resource dependencies
- API testing using cURL
- Structured request/response handling

---

## Stage 4 – Amazon Bedrock Integration

Integrated the serverless API with Amazon Bedrock to enable real AI inference.

### What was implemented

- Verified Bedrock model availability
- Explored available foundation models
- Tested the Converse API
- Successfully invoked Amazon Nova Micro
- Diagnosed cross-region inference profile behavior
- Implemented direct model invocation using `amazon.nova-micro-v1:0`

### Key Learning Outcomes

- Amazon Bedrock model access
- Converse API
- Model IDs vs inference profiles
- Cross-region inference
- IAM permissions for AI services
- End-to-end AI request flow

---

## Remaining Roadmap

- [x] Terraform Infrastructure
- [x] Remote Terraform State
- [x] AWS Lambda
- [x] API Gateway
- [x] Amazon Bedrock Integration
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Amazon OpenSearch Vector Store
- [ ] CloudWatch Dashboards
- [ ] CloudWatch Alarms
- [ ] GitHub Actions CI/CD
- [ ] Automated Testing
- [ ] Security Hardening
- [ ] Cost Optimization