FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_LINK_MODE=copy

WORKDIR /app

# uv ni rasmiy obrazdan nusxalab olish
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Fayllar fastapi-project ichida bo'lgani uchun yo'lni aniq ko'rsatamiz
COPY fastapi-project/pyproject.toml fastapi-project/uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

# Qolgan kodlarni nusxalash
COPY . .

EXPOSE 8000

CMD ["uv", "run", "fastapi", "run", "fastapi-project/main.py", "--host", "0.0.0.0", "--port", "8000"]