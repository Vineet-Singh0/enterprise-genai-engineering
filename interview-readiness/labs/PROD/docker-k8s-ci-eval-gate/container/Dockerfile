# LAB-11 educational packaging sketch for the LAB-07-style serving edge.
# Default lab validation does NOT require a Docker daemon — manifests are checked as text.
FROM python:3.12-slim

WORKDIR /app

# Install only what the mini service needs (keep aligned with LAB-07 mentally).
COPY requirements-service.txt .
RUN pip install --no-cache-dir -r requirements-service.txt

COPY app/ ./app/

ENV PORT=8080
EXPOSE 8080

# Non-root recommendation (educational): document in README; keep simple here.
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]
