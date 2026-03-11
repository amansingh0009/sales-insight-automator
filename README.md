# Sales Insight Automator

A production‑ready containerized application that allows users to upload sales data and receive a professional summary via email. The frontend is a React SPA hosted on Vercel; the backend is a FastAPI service that runs on Render or any container host.

---

## Features

- Upload CSV or XLSX sales datasets
- Enter recipient email
- Backend summarizes data with an LLM (Google Gemini / Groq Llama3)
- Summary emailed via SMTP or SendGrid
- Swagger documentation at `/docs`
- CORS, rate limiting, input validation
- Containerized with Docker & docker-compose
- CI/CD via GitHub Actions

---

## Getting Started

### Prerequisites

- Docker & docker-compose
- Node.js >= 18 (for local frontend development)
- Python 3.11

### Setup

1. **Clone repository**

   ```bash
   git clone https://github.com/yourorg/sales-insight-automator.git
   cd sales-insight-automator
   ```

2. **Copy environment file**

   ```bash
   cp .env.example .env
   # fill in secrets (SMTP, SendGrid, AI credentials)
   ```

3. **Run with docker-compose (development)**

   ```bash
   docker-compose up --build
   ```

   - Backend accessible at `http://localhost:8000`
   - Frontend at `http://localhost:3000`

4. **Swagger/OpenAPI docs**

   Visit `http://localhost:8000/docs` to explore the API.

### Local frontend development

```bash
cd frontend
npm install
npm start
```

### Python linting

```bash
cd backend
pip install -r requirements.txt
flake8 .
```

---

## Deployment

- **Frontend:** Push `frontend` code to Vercel (connect GitHub repo). Set `REACT_APP_API_URL` to your backend URL.
- **Backend:** Deploy `backend` container on Render or any Docker host. Configure environment variables accordingly.

---

## Security

- File uploads limited to 5 MB (configurable via `MAX_FILE_SIZE`).
- Emails validated using pydantic's `EmailStr`.
- Rate limiting applied (5 requests per minute per IP).
- CORS restricted by `CORS_ORIGINS` env var.
- Secrets stored in environment variables; never committed.
- Input sanitized by relying on Pandas and strict parsing.

---

## Example

### Sample CSV

See `example_sales.csv` in repo root.

### Sample request (curl)

```bash
curl -X POST "http://localhost:8000/analyze" \
  -F "file=@example_sales.csv" \
  -F "email=test@example.com"
```

Response:

```json
{"summary": "You are a sales analyst..."}
```

---

## Example Dataset

A basic CSV, no headers required. See `example_sales.csv`.

## CI/CD

A GitHub Actions workflow (`.github/workflows/ci.yml`) runs on pull requests:

- Installs Python & Node
- Lints backend with flake8
- Builds frontend (tests omitted)

---

## License

MIT
