FROM python:3.13-slim
WORKDIR /srv
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY docks docks
COPY app.py stations.csv ./
CMD ["flask", "run", "--host", "0.0.0.0", "--port", "8000"]
