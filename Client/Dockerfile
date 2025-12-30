FROM python:3.12-slim

WORKDIR /app
COPY client.py /app/client.py

ENV SERVER_HOST=server
ENV SERVER_PORT=9000
ENV COLLATZ_COUNT=10000000

CMD ["python", "-u", "client.py"]