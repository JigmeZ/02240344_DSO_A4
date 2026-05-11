# CI/CD Pipeline Report
## DSO Assignment 4

---

## What I Built

A Flask web app with automated testing and deployment using GitHub Actions and Render.

---

## Project Files

```
├── app.py              # Flask web app
├── test_app.py         # Unit tests
├── requirements.txt    # Dependencies
├── render.yaml         # Render config
└── .github/
    └── workflows/
        └── ci.yml      # CI/CD pipeline
```

---

## Live App URL
RENDER
link - https://dso-a4.onrender.com

| Endpoint | Result |
|----------|--------|
| `/` | Hello message |
| `/health` | Health check |
| `/add/3/4` | Returns 7 |

---

## Test Results

```
test_app.py::test_home_math      PASSED 
test_app.py::test_home_route     PASSED 
test_app.py::test_health_route   PASSED 
test_app.py::test_add_route      PASSED 
test_app.py::test_add_zeros      PASSED 

5 passed in 0.15s
```

---

## How the Pipeline Works

Every time I push to GitHub, it automatically:

1. Installs dependencies
2. Runs all tests
3. Deploys to Render (only if tests pass)

---

## Screenshots

### GitHub Actions — Pipeline Passing
![alt text](public/github.png)

### Render — Live Deployment
![alt text](public/render.png)

### Live App in Browser
![alt text](public/1.png)

---

## Tools Used

| Tool | Purpose |
|------|---------|
| Flask | Backend app |
| pytest | Unit testing |
| GitHub Actions | Automate pipeline |
| Render | Host the app |