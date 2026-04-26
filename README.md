# HTML to PDF service

Minimal FastAPI service that converts a JSON `html` field to an A4 PDF.

## Run with Docker

```bash
docker build -t html-to-pdf-service .
docker run --rm -p 8000:8000 html-to-pdf-service
```

## Convert HTML

```bash
curl -X POST http://localhost:8000/pdf \
  -H "Content-Type: application/json" \
  -d '{"html":"<html><body><h1>Hello</h1></body></html>"}' \
  --output document.pdf
```

## Health check

```bash
curl http://localhost:8000/health
```
