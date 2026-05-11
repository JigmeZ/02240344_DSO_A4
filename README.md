# 02240344_DSO_A4

# CI/CD Pipeline — Flask + GitHub Actions + Render

A complete DevOps pipeline with automated build, test, and deployment.

---

##  Project Structure

```
project/
├── app.py                        # Flask backend application
├── test_app.py                   # pytest unit tests
├── requirements.txt              # Python dependencies
├── render.yaml                   # Render deployment config
└── .github/
    └── workflows/
        └── ci.yml                # GitHub Actions CI/CD pipeline
```

---

## 🛠 Tech Stack

| Tool             | Purpose                        |
|------------------|-------------------------------|
| Flask            | Backend web framework          |
| pytest           | Unit testing                   |
| GitHub Actions   | CI/CD automation               |
| Render           | Cloud deployment platform      |
| Gunicorn         | Production WSGI server         |

---

## CI/CD Pipeline Flow

```
Push to main
     │
     ▼
┌─────────────────────┐
│  1. Checkout code   │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  2. Setup Python    │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  3. Install deps    │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  4. Lint check      │
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  5. Run pytest      │
└────────┬────────────┘
         │
     All pass?
     /       \
   YES        NO
    │          │
    ▼          ▼
┌──────────┐   Pipeline fails
│  Deploy  │    (no deploy)
│ to Render│
└──────────┘
```

---

##  Running Tests Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run tests
pytest test_app.py -v
```

Expected output:
```
test_app.py::test_home_math      PASSED
test_app.py::test_home_route     PASSED
test_app.py::test_health_route   PASSED
test_app.py::test_add_route      PASSED
test_app.py::test_add_zeros      PASSED

5 passed in 0.12s
```

---

## Running the App Locally

```bash
python app.py
```

Visit: http://localhost:5000

| Endpoint       | Response                              |
|----------------|---------------------------------------|
| `GET /`        | `{"message": "Hello from CI/CD..."}` |
| `GET /health`  | `{"status": "healthy"}`              |
| `GET /add/3/4` | `{"result": 7}`                      |

---

## Deployment Setup (Render)

### Step 1 — Create Render Web Service
1. Go to [render.com](https://render.com) → **New → Web Service**
2. Connect your GitHub repository
3. Set:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
   - **Auto-Deploy:**  Enabled

### Step 2 — Get Deploy Hook URL
1. In Render → your service → **Settings → Deploy Hook**
2. Copy the URL

### Step 3 — Add GitHub Secret
1. In GitHub → your repo → **Settings → Secrets → Actions**
2. Add secret: `RENDER_DEPLOY_HOOK_URL` = paste the URL

### Step 4 — Push & Watch It Deploy!
```bash
git add .
git commit -m "feat: initial CI/CD setup"
git push origin main
```
  
