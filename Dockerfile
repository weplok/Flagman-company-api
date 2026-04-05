FROM python:3.11-slim

COPY requirements.txt /temp/requirements.txt
COPY app /app/app
WORKDIR /app
EXPOSE 8030

RUN pip install -r /temp/requirements.txt

RUN adduser --disabled-password api-user

USER api-user
