FROM python:3.12-slim

WORKDIR /app
COPY server.py /app/server.py

EXPOSE 9000

ENV HOST=0.0.0.0
ENV PORT=9000
ENV MAX_N=100000000

CMD ["python", "-u", "server.py"]