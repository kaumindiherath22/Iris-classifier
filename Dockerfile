# ── Stage 1: Train ────────────────────────────────────────────────────────────
FROM python:3.11-slim AS trainer
WORKDIR /build
COPY requirements.txt train.py ./
RUN mkdir app && pip install --no-cache-dir -r requirements.txt && python train.py

# ── Stage 2: Serve ────────────────────────────────────────────────────────────
FROM python:3.11-slim AS runtime
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/main.py .
COPY --from=trainer /build/app/model.joblib .
ENV MODEL_PATH=/app/model.joblib
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
