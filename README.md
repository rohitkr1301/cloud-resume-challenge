# Azure Cloud Resume Challenge

A cloud-hosted resume built on Microsoft Azure to demonstrate hands-on
experience with infrastructure as code, serverless computing, software testing,
cloud networking, identity management and CI/CD automation.

🌐 **Live website:** [resume.rohitkumar.design](https://resume.rohitkumar.design)

## Architecture

### Frontend
- HTML, CSS and JavaScript
- Azure Blob Storage static website hosting
- Cloudflare DNS, CDN and HTTPS

### Backend
- Azure Functions — Flex Consumption
- Python 3.12
- Azure Cosmos DB — Serverless
- REST API

### Infrastructure
- Terraform
- AzureRM provider
- Remote Terraform state in Azure Blob Storage
- Microsoft Entra ID
- Role-Based Access Control (RBAC)
- User-assigned managed identity

### Testing and CI/CD
- pytest
- Python unittest.mock
- GitHub Actions
- Git

## Project Status

| Component | Status |
|---|---|
| Static resume website | Complete |
| Custom domain and HTTPS | Complete |
| Visitor counter API | Deployed — end-to-end verification pending |
| Cosmos DB integration | Implemented |
| Azure infrastructure import into Terraform | Complete |
| Terraform remote state | Complete |
| State versioning and soft deletion | Complete |
| Python application refactoring | Complete |
| Python unit testing and mocking | Initial test passing |
| GitHub Actions CI | In progress |
| Azure OIDC authentication | Planned |
| Automated Azure deployment | Planned |
| Separate DEV and PROD environments | Planned |
| Terraform Cloudflare DNS | Planned |
| Monitoring and observability | Planned |

## Application Architecture

The backend separates HTTP request handling from visitor counter logic
to improve maintainability and testability.

- `function_app.py` — Azure Functions HTTP endpoint and application configuration.
- `visitor_counter.py` — Visitor counter logic.
- `function_app_test.py` — Automated unit tests using pytest and mock objects.

Dependency injection allows the visitor counter to be tested independently
of Azure Cosmos DB without requiring cloud credentials or modifying live data.

## Automated Testing

The initial unit test verifies:

- Correct visitor count increment.
- Correct database read operation.
- Correct database write operation.
- Expected return value.

Tests are executed locally using:

```bash
python -m pytest -v
```

External database dependencies are mocked using Python's `unittest.mock` module.

## Current CI Pipeline

```text
Push to main
    ↓
GitHub Actions
    ↓
Ubuntu runner
    ↓
Checkout repository
    ↓
Configure Python 3.12
    ↓
Install dependencies
    ↓
Automated pytest execution (in progress)
```

Automated deployment will be introduced after CI testing and secure
Azure authentication are configured.

## Engineering Decisions

### Azure Blob Storage instead of Static Web Apps

Azure Blob Storage was selected to gain practical experience with the
underlying storage, DNS, HTTPS and infrastructure components instead
of using a more abstracted hosting platform.

### Brownfield infrastructure migration

Existing Azure infrastructure was imported into Terraform to demonstrate
the transition from manually provisioned infrastructure to infrastructure
as code without unnecessarily recreating existing resources.

### Terraform remote state

Terraform state is stored in a dedicated Azure Storage account with:

- Microsoft Entra ID authentication
- RBAC-based access control
- State locking
- Blob versioning
- Blob and container soft deletion
- Disabled shared key authentication

### Separate bootstrap infrastructure

The Terraform backend was provisioned through a separate bootstrap
Terraform project to avoid the dependency between Terraform state
and the infrastructure required to store it.

### Application refactoring and dependency injection

Database interaction logic was separated from HTTP request handling
to reduce coupling and enable isolated unit testing.

### Mocking external services

Cosmos DB operations are simulated during unit testing to eliminate
dependencies on live infrastructure, network connectivity and cloud
credentials.

### GitHub OIDC

The deployment pipeline is being designed to authenticate to Azure
using workload identity federation rather than long-lived client secrets.

## Roadmap

### CI/CD
- [x] Configure GitHub Actions workflow
- [x] Configure Python runtime and dependencies
- [x] Implement initial pytest unit test
- [ ] Automate pytest execution through GitHub Actions
- [ ] Implement CI quality gates
- [ ] Configure GitHub-to-Azure OIDC authentication
- [ ] Automate frontend deployment
- [ ] Automate Azure Functions deployment

### Infrastructure as Code
- [x] Import existing Azure infrastructure
- [x] Configure remote Terraform state
- [x] Implement state protection
- [ ] Manage Cloudflare DNS through Terraform
- [ ] Implement reusable Terraform modules
- [ ] Create independent DEV and PROD environments
- [ ] Integrate Terraform validation and planning into CI/CD

### Security and Reliability
- [ ] Migrate Cosmos DB authentication to managed identity
- [ ] Verify API authentication and CORS configuration
- [ ] Implement atomic visitor count updates
- [ ] Configure Application Insights
- [ ] Implement monitoring and alerting
- [ ] Verify end-to-end application functionality

## Skills Demonstrated

- Azure cloud infrastructure
- Serverless application deployment
- Infrastructure as Code
- Brownfield infrastructure migration
- Terraform state management
- Cloud identity and access management
- Python application development
- Refactoring and dependency injection
- Unit testing and mocking
- Git version control
- DNS and HTTPS configuration
- GitHub Actions workflow configuration

## Author

**Rohit Kumar**

[GitHub](https://github.com/rohitkr1301) |
[Live Website](https://resume.rohitkumar.design)