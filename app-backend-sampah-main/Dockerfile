FROM python:3.9-slim

WORKDIR /code

# Install system dependencies yang dibutuhkan untuk load model image
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY ./requirements.txt /code/requirements.txt

RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

COPY . .

# Port 7860 adalah port standar yang fleksibel untuk cloud deployment
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "7860"]