FROM python:3.12-slim

WORKDIR /var/www/app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install uv

COPY . .

RUN set -ex && uv sync
