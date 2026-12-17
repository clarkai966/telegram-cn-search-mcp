FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app
COPY pyproject.toml README.md ./
COPY telegram_cn_search_mcp ./telegram_cn_search_mcp
RUN pip install --no-cache-dir .

ENTRYPOINT ["telegram-cn-search-mcp"]
