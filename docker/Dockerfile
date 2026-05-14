FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

RUN apt-get update && apt-get install -y --no-install-recommends \
    uwsgi \
    uwsgi-plugin-python3 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /kameo

COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY src ./src

ENV PYTHONPATH="/kameo/src:${PYTHONPATH}" \
    DJANGO_SETTINGS_MODULE="kameo.settings"

COPY docker/app/uwsgi.ini /kameo/uwsgi.ini

EXPOSE 8000

CMD ["uwsgi", "--ini", "/kameo/uwsgi.ini"]
