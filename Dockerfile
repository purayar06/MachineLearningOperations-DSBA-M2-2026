FROM python:3.13.11

WORKDIR /app/FastAPI

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./FastAPI/ .

EXPOSE 8000

CMD ["fastapi", "run", "main.py", "--host", "0.0.0.0", "--port", "8000"]
