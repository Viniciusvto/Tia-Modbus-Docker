FROM python:3.12

WORKDIR /app

COPY python/requirements.txt .

RUN pip install -r requirements.txt

COPY python/ .

ENTRYPOINT ["python", "cli.py"]
