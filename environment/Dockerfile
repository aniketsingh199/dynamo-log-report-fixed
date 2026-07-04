FROM python:3.11-slim@sha256:0d970979a0224d45d625fc9e59d57a2c27b0c3cc3661eb1af0b4453b05421d0a

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

COPY access.log /app/access.log
