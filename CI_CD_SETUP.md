CI/CD Pipeline Setup Documentation
===================================

# CI/CD Pipeline for Flask Application

This project includes a complete CI/CD pipeline setup with multiple options: GitHub Actions, Jenkins, and GitLab CI/CD.

## Project Structure

```
.
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # GitHub Actions workflow
├── tests/
│   └── test_app.py            # Unit tests
├── app.py                      # Flask application
├── Dockerfile                  # Docker configuration
├── docker-compose.yml          # Docker Compose for local testing
├── requirements.txt            # Python dependencies
├── pytest.ini                  # Pytest configuration
├── Jenkinsfile                 # Jenkins pipeline configuration
├── .gitlab-ci.yml              # GitLab CI/CD configuration
└── README.md                   # This file
```

## Features

✅ **Automated Testing** - Runs pytest on every push
✅ **Docker Build** - Builds Docker image automatically  
✅ **Security Scanning** - Bandit and Safety checks
✅ **Automated Deployment** - Deploys to test environment
✅ **Code Coverage** - Tracks test coverage
✅ **Multiple CI/CD Tools** - GitHub Actions, Jenkins, GitLab

## Setup Instructions

### 1. GitHub Actions (Recommended)

#### Prerequisites:
- GitHub repository with main branch
- GitHub account

#### Steps:
1. Push your code to GitHub
2. GitHub Actions workflow is automatically detected from `.github/workflows/ci-cd.yml`
3. The pipeline triggers on every push to the `main` branch
4. View results in the "Actions" tab on GitHub

#### Pipeline Steps:
- **Build & Test**: Installs dependencies and runs tests
- **Build Docker**: Creates Docker image
- **Deploy to Test**: Runs app in test environment and verifies it
- **Security Scan**: Runs Bandit and Safety checks
- **Notify**: Reports final status

### 2. Jenkins Pipeline

#### Prerequisites:
- Jenkins server installed
- Docker installed on Jenkins agent
- GitHub webhook configured

#### Steps:
1. Create a new Pipeline job in Jenkins
2. Point to the `Jenkinsfile` in your repository
3. Configure GitHub webhook to trigger builds
4. Jenkins will automatically run the pipeline on push

#### Configuration:
- Edit the Git URL in the `Checkout` stage
- Configure credentials for Docker registry push (if needed)
- Set up email notifications for build status

### 3. GitLab CI/CD

#### Prerequisites:
- GitLab repository
- GitLab Runner configured

#### Steps:
1. The `.gitlab-ci.yml` file is automatically detected
2. Pipeline triggers on push to main branch
3. View results in "CI/CD" → "Pipelines" section

## Local Development

### Using Docker Compose

```bash
# Start development environment
docker-compose up app-dev

# Run tests in Docker
docker-compose up app-test

# Start production-like environment
docker-compose up app-prod
```

### Manual Testing

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests locally
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=. --cov-report=html

# Run security checks
bandit -r .
safety check --file requirements.txt

# Run the app
python app.py
```

## Pipeline Workflow

```
Push to main branch
        ↓
    [GitHub Actions / Jenkins / GitLab]
        ↓
    [Test Job]
        ├── Install dependencies
        ├── Run pytest
        └── Run security scan
        ↓
    [Build Docker Image]
        └── Build and tag Docker image
        ↓
    [Deploy to Test]
        ├── Start container
        ├── Health check
        └── Verify response
        ↓
    [Notify]
        └── Report status
```

## Environment Variables

### GitHub Actions
No secrets required for basic setup. For Docker registry push, add:
- `DOCKER_USERNAME`
- `DOCKER_PASSWORD`
- `DOCKER_REGISTRY`

### Jenkins
Configure in Jenkins credentials:
- Docker registry credentials
- GitHub credentials
- Any custom environment variables

### GitLab
Set in GitLab project settings under CI/CD Variables:
- `DOCKER_REGISTRY_URL`
- `DOCKER_USERNAME`
- `DOCKER_PASSWORD`

## Test Results

Tests include:
- ✓ Home route returns 200 status code
- ✓ Content matches expected message
- ✓ Content type is HTML
- ✓ Invalid routes return 404
- ✓ Flask app instance exists
- ✓ App can be set to testing mode
- ✓ Home function is callable

## Deployment Environments

### Development
- Local development environment
- Auto-reload enabled
- Debug mode active

### Testing
- Automated test environment
- Full test suite execution
- Health checks performed

### Production
- Production-like configuration
- Container restart policy
- Exposed on port 5002 (in docker-compose)

## Monitoring & Notifications

### GitHub Actions
- View detailed logs in Actions tab
- Automatic notifications for failures
- Badge available for README

### Jenkins
- Email notifications
- Slack integration available
- Pipeline visualization

### GitLab
- Merge request integration
- Email and Slack notifications
- Pipeline status badges

## Troubleshooting

### Tests fail locally
```bash
# Clear cache and reinstall
pip install --upgrade -r requirements.txt
pytest --cache-clear
```

### Docker build fails
```bash
# Rebuild without cache
docker build --no-cache -t ci-cd-app .
```

### Port conflicts
```bash
# Find and stop containers using port 5000
docker ps
docker stop <container_id>
```

## Next Steps

1. **Set up registry credentials** - For pushing to Docker Hub or private registry
2. **Configure notifications** - Slack, email, or Teams integration
3. **Add staging environment** - Additional deployment step
4. **Performance testing** - Add load testing to pipeline
5. **Manual approval gates** - Before production deployment

## Additional Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Jenkins Documentation](https://www.jenkins.io/doc/)
- [GitLab CI/CD Documentation](https://docs.gitlab.com/ee/ci/)
- [Docker Documentation](https://docs.docker.com/)
- [Pytest Documentation](https://docs.pytest.org/)

## Security Best Practices

✓ Use secrets for sensitive data (never hardcode credentials)
✓ Run security scans regularly (Bandit, Safety)
✓ Keep dependencies updated
✓ Use signed commits
✓ Implement branch protection rules
✓ Review logs regularly for suspicious activity

---
Created for CI/CD Pipeline Setup - 2025
