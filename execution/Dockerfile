FROM python:3.12-slim

WORKDIR /app

RUN pip install --no-cache-dir pytest

RUN useradd --create-home sandboxuser

USER sandboxuser

ENV PYTHONDONTWRITEBYTECODE=1

CMD ["python", "-m", "pytest", "-v", "-p", "no:cacheprovider"]
