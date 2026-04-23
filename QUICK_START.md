# Quick Start Guide for CI/CD Pipeline

## Step 1: Initialize Git Repository

```bash
git init
git add .
git commit -m "Initial commit with CI/CD setup"
```

## Step 2: Choose Your CI/CD Platform

### Option A: GitHub Actions (Easiest)

1. Create a GitHub repository
2. Push your code:
   ```bash
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
   git branch -M main
   git push -u origin main
   ```
3. Go to your GitHub repository → **Actions** tab
4. You'll see the pipeline automatically running!

### Option B: Jenkins

1. Create a new Pipeline job in Jenkins
2. In "Pipeline" section, select "Pipeline script from SCM"
3. Choose Git repository
4. Specify the `Jenkinsfile` path
5. Save and trigger the job

### Option C: GitLab CI/CD

1. Create a GitLab repository
2. Push your code:
   ```bash
   git remote add origin https://gitlab.com/YOUR-USERNAME/YOUR-REPO.git
   git branch -M main
   git push -u origin main
   ```
3. Go to your project → **CI/CD** → **Pipelines**
4. Pipeline will automatically start!

## Step 3: Test Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest tests/ -v

# Build Docker image
docker build -t ci-cd-app .

# Run the app
python app.py

# In another terminal, test it
curl http://localhost:5000/
```

## Step 4: Configure Webhooks (Jenkins only)

1. GitHub: Settings → Webhooks → Add webhook
2. Payload URL: `http://YOUR-JENKINS-URL/github-webhook/`
3. Content type: `application/json`
4. Events: Push events

## Step 5: Monitor Pipeline

- **GitHub Actions**: Actions tab shows all workflow runs
- **Jenkins**: Jenkins dashboard shows job history
- **GitLab**: CI/CD → Pipelines shows all runs

## Pipeline Triggers

The pipeline automatically triggers when you:
- Push to the `main` branch
- Create a pull request to `main`

## View Test Results

1. **Code Coverage**: Check the pipeline logs for coverage percentage
2. **Security Scan**: Look for Bandit and Safety results
3. **Docker Build**: Verify image was built successfully
4. **Deployment**: Check health check passed on test environment

## Common Issues & Solutions

### Pipeline not triggering
- Ensure you're pushing to the `main` branch
- Check webhook configuration
- Verify repository settings

### Tests failing
```bash
# Run locally to debug
pytest tests/ -v
```

### Docker build failing
```bash
# Check Dockerfile syntax
docker build -t test-image .
```

### Port already in use
```bash
# Kill process using port 5000
# On Linux/Mac: lsof -i :5000 | grep LISTEN | awk '{print $2}' | xargs kill
# On Windows: netstat -ano | findstr :5000
```

## What's Happening in the Pipeline

1. **Test** - Runs all unit tests
2. **Build** - Creates Docker image
3. **Security** - Scans for vulnerabilities
4. **Deploy** - Runs app in test environment
5. **Verify** - Checks if app is working

## Next Steps After Setup

1. Add more tests to `tests/test_app.py`
2. Configure Docker registry for production deployment
3. Set up notifications (Slack, email)
4. Add staging environment
5. Configure branch protection rules

## Files Explained

| File | Purpose |
|------|---------|
| `.github/workflows/ci-cd.yml` | GitHub Actions configuration |
| `Jenkinsfile` | Jenkins pipeline definition |
| `.gitlab-ci.yml` | GitLab CI/CD configuration |
| `tests/test_app.py` | Unit tests for the app |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Docker image definition |
| `docker-compose.yml` | Local environment setup |
| `pytest.ini` | Test configuration |

---
Happy CI/CD-ing! 🚀
