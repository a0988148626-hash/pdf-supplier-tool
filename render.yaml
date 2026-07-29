services:
  - type: web
    name: pdf-supplier-tool
    runtime: python-3.11
    buildCommand: apt-get update && apt-get install -y build-essential libmupdf-dev libjpeg-dev libpng-dev zlib1g-dev libfreetype6-dev && pip install --no-cache-dir -r requirements.txt
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: "3.11.9"
